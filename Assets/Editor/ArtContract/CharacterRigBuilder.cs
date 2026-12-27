using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEngine;

namespace MatchBall.EditorTools
{
    /// <summary>
    /// Construye un prefab de personaje cutout a partir de un manifiesto
    /// Assets/Art/Characters/&lt;name&gt;/parts.json + Parts/*.png.
    ///
    /// No usa skinning: cada parte es hija de un hueso vacio. Rotar el hueso mueve
    /// la parte. El pivote visual se logra compensando el offset del sprite, asi el
    /// importer puede quedar con pivot centrado.
    /// </summary>
    public static class CharacterRigBuilder
    {
        const string Root = "Assets/Art/Characters";

        [Serializable] public class BoneDef
        {
            public string name;
            public string parent;
            public bool structural;
            public float[] joint_canvas;
        }

        [Serializable] public class PartDef
        {
            public string part;
            public string file;
            public string bone;
            public string parent;
            public int[] canvas_offset;
            public int[] size;
            public float[] pivot_norm;
            public float[] joint_canvas;
            public int z;
        }

        [Serializable] public class RigManifest
        {
            public string character;
            public int[] canvas;
            public int ppu;
            public BoneDef[] bones;
            public PartDef[] parts;
        }

        [MenuItem("Tools/Art/Rebuild All Character Rigs")]
        public static void RebuildAll()
        {
            if (!AssetDatabase.IsValidFolder(Root))
            {
                Debug.LogWarning($"[Rig] no existe {Root}");
                return;
            }

            foreach (var dir in AssetDatabase.GetSubFolders(Root))
                Build(dir);
        }

        [MenuItem("Tools/Art/Rebuild Selected Character Rig")]
        public static void RebuildSelected()
        {
            var dir = System.IO.Path.GetDirectoryName(AssetDatabase.GetAssetPath(Selection.activeObject));
            if (string.IsNullOrEmpty(dir)) { Debug.LogWarning("[Rig] selecciona algo dentro de Assets/Art/Characters/<name>"); return; }
            Build(dir);
        }

        public static void Build(string folder)
        {
            folder = folder.Replace('\\', '/');
            var manifestPath = $"{folder}/parts.json";
            if (!System.IO.File.Exists(manifestPath))
            {
                Debug.LogWarning($"[Rig] sin manifiesto: {manifestPath}");
                return;
            }

            var manifest = JsonUtility.FromJson<RigManifest>(System.IO.File.ReadAllText(manifestPath));
            if (manifest == null || manifest.parts == null || manifest.parts.Length == 0)
            {
                Debug.LogError($"[Rig] manifiesto vacio: {manifestPath}");
                return;
            }

            int W = manifest.canvas[0], H = manifest.canvas[1];
            float ppu = Mathf.Max(1, manifest.ppu);

            // 1. importer: sprite, ppu, sin compresion, alpha
            foreach (var p in manifest.parts)
            {
                var asset = $"{folder}/Parts/{p.file}";
                var imp = AssetImporter.GetAtPath(asset) as TextureImporter;
                if (imp == null)
                {
                    Debug.LogError($"[Rig] no se pudo importar {asset}");
                    continue;
                }

                bool dirty =
                    imp.textureType != TextureImporterType.Sprite ||
                    imp.spriteImportMode != SpriteImportMode.Single ||
                    !Mathf.Approximately(imp.spritePixelsPerUnit, ppu) ||
                    imp.textureCompression != TextureImporterCompression.Uncompressed ||
                    imp.mipmapEnabled || !imp.alphaIsTransparency;

                if (dirty)
                {
                    imp.textureType = TextureImporterType.Sprite;
                    imp.spriteImportMode = SpriteImportMode.Single;
                    imp.spritePixelsPerUnit = ppu;
                    imp.textureCompression = TextureImporterCompression.Uncompressed;
                    imp.mipmapEnabled = false;
                    imp.alphaIsTransparency = true;
                    imp.filterMode = FilterMode.Bilinear;
                    imp.SaveAndReimport();
                }
            }

            var bonesByName = manifest.bones.ToDictionary(b => b.name, b => b);

            Vector2 CanvasToUnits(float cx, float cy) => new Vector2(cx / ppu, (H - cy) / ppu);
            Vector2 JointUnits(BoneDef b) =>
                b.joint_canvas == null ? Vector2.zero : CanvasToUnits(b.joint_canvas[0], b.joint_canvas[1]);

            // 2. root + huesos
            var rootGo = new GameObject(manifest.character);
            var boneGo = new Dictionary<string, Transform>();

            // dos pasadas: crear todos, despues enlazar (el orden del JSON no importa)
            foreach (var b in manifest.bones)
            {
                var go = new GameObject($"bone_{b.name}");
                boneGo[b.name] = go.transform;
            }

            var rootBone = manifest.bones.FirstOrDefault(b => string.IsNullOrEmpty(b.parent));
            foreach (var b in manifest.bones)
            {
                var t = boneGo[b.name];
                if (string.IsNullOrEmpty(b.parent) || !boneGo.TryGetValue(b.parent, out var parent))
                {
                    t.SetParent(rootGo.transform, false);
                    t.localPosition = JointUnits(b);
                }
                else
                {
                    t.SetParent(parent, false);
                    t.localPosition = JointUnits(b) - JointUnits(bonesByName[b.parent]);
                }
            }

            // 3. sprites
            foreach (var p in manifest.parts.OrderByDescending(p => p.z))
            {
                var asset = $"{folder}/Parts/{p.file}";
                var sprite = AssetDatabase.LoadAssetAtPath<Sprite>(asset);
                if (sprite == null)
                {
                    Debug.LogError($"[Rig] {asset} no es un Sprite (revisa el importer)");
                    continue;
                }

                if (!boneGo.TryGetValue(p.bone, out var bone))
                {
                    Debug.LogError($"[Rig] {p.part}: hueso '{p.bone}' inexistente");
                    continue;
                }

                var go = new GameObject($"spr_{p.part}");
                go.transform.SetParent(bone, false);

                var center = CanvasToUnits(
                    p.canvas_offset[0] + p.size[0] / 2f,
                    p.canvas_offset[1] + p.size[1] / 2f);
                var joint = CanvasToUnits(p.joint_canvas[0], p.joint_canvas[1]);
                go.transform.localPosition = center - joint;

                var sr = go.AddComponent<SpriteRenderer>();
                sr.sprite = sprite;
                sr.sortingOrder = p.z;
            }

            // 4. prefab
            var prefabPath = $"{folder}/{manifest.character}.prefab";
            PrefabUtility.SaveAsPrefabAsset(rootGo, prefabPath);
            UnityEngine.Object.DestroyImmediate(rootGo);
            AssetDatabase.SaveAssets();

            Debug.Log($"[Rig] {manifest.character}: {manifest.parts.Length} partes, {manifest.bones.Length} huesos -> {prefabPath}");
        }
    }
}
