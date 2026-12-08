#if UNITY_EDITOR
// G2 — validador de catálogo de audio (design D6). Menu: Tools > Audio > Validate Catalog.
// Corre también como IPreprocessBuildWithReport (callbackOrder 100, después de AppIconBuildGuard).
//
// MODO WARN (S1b): mientras AudioCatalog.CatalogPending sea true, todo hallazgo se reporta como
// warning y el build NO se bloquea, porque los 34 archivos todavía no existen (S2a/S2b) y los
// strings legacy se migran recién en el swap. S2b pone CatalogPending en false (tarea 6.1) y el
// mismo código pasa a LogError + BuildFailedException sin tocar nada más.
//
// La allowlist temporal es el catálogo entero (AudioCatalog.AllIds): los IDs que aún no tienen
// asset se listan uno por uno, así el reporte es exactamente "qué falta" y no un "rojo" opaco.

using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text;
using System.Text.RegularExpressions;
using IOPath = System.IO.Path;
using Infra.UnityAudio;
using UnityEditor;
using UnityEditor.Build;
using UnityEditor.Build.Reporting;
using UnityEngine;

namespace DarkVoid.Audio
{
    public sealed class ValidateAudioCatalog : IPreprocessBuildWithReport
    {
        const string AudioRoot = "Assets/Audio";
        const string MusicDir = "Assets/Audio/Music";
        const string SfxDir = "Assets/Audio/Sfx";
        const string MusicPrefabPath = "Assets/Prefabs/Music.prefab";
        const string ProvenancePath = "Docs/audio/provenance-v1.csv";
        const string SourceRoot = "Assets/Scripts";
        const string SceneRoot = "Assets/Scenes";
        const string PrefabRoot = "Assets/Prefabs";

        static readonly string[] ClipExtensions = { "*.wav", "*.ogg", "*.mp3", "*.aiff" };

        // Nombres que el swap de S2b elimina (R-CNT-9 / A4).
        static readonly string[] LegacyNames =
        {
            "pop", "pop2", "Tick", "Win", "Lose", "CollisionBalls",
            "Mystery", "Happy", "notification_up", "SamplePowerUpSFX", "StartGame"
        };

        static readonly Regex SerializedName =
            new Regex(@"^\s*(?:sfxName|music):\s*(\S+)\s*$", RegexOptions.Multiline);

        static readonly Regex CodeLiteral =
            new Regex(@"Play(?:Sfx|Music)\(\s*""([^""]*)""\s*\)");

        static readonly Regex AudioSourceBlock =
            new Regex(@"--- !u!82 &-?\d+\r?\n(.*?)(?=\r?\n--- !u!|\Z)", RegexOptions.Singleline);

        static readonly Regex MixerGroup = new Regex(@"OutputAudioMixerGroup: \{fileID: (-?\d+)");

        static readonly Regex ContractName = new Regex(@"^[a-z][a-z0-9_]*$");

        public int callbackOrder { get { return 100; } }

        // ------------------------------------------------------------------ entry points

        [MenuItem("Tools/Audio/Validate Catalog")]
        public static void ValidateFromMenu()
        {
            List<string> findings = Validate();

            if (findings.Count == 0)
            {
                Debug.Log(string.Format(
                    "[G2] Catálogo de audio OK: {0} IDs ({1} música + {2} SFX), {3} archivos esperados.",
                    AudioCatalog.AllIds.Length, AudioCatalog.MusicIds.Length, AudioCatalog.SfxIds.Length,
                    ExpectedFileCount()));
                return;
            }

            string body = string.Join("\n  · ", findings);
            if (AudioCatalog.CatalogPending)
            {
                Debug.LogWarning(string.Format(
                    "[G2] Modo WARN (AudioCatalog.CatalogPending = true): {0} hallazgos como warning, el build no se bloquea.\n"
                    + "  · {1}", findings.Count, body));
            }
            else
            {
                Debug.LogError(string.Format("[G2] {0} errores de catálogo:\n  · {1}", findings.Count, body));
            }
        }

        public void OnPreprocessBuild(BuildReport report)
        {
            List<string> findings = Validate();
            if (findings.Count == 0)
            {
                Debug.Log("[G2] Catálogo de audio OK antes del build.");
                return;
            }

            if (AudioCatalog.CatalogPending)
            {
                Debug.LogWarning(string.Format(
                    "[G2] Build continúa en modo WARN: {0} IDs pendientes de asset / strings legacy por migrar.",
                    findings.Count));
                return;
            }

            var sb = new StringBuilder("[G2] Build bloqueado por el catálogo de audio.\n");
            foreach (string finding in findings.Take(20)) sb.AppendLine("  · " + finding);
            if (findings.Count > 20) sb.AppendLine("  … " + (findings.Count - 20) + " hallazgos más en la consola.");
            throw new BuildFailedException(sb.ToString());
        }

        // ------------------------------------------------------------------ assertions

        private static List<string> Validate()
        {
            var findings = new List<string>();
            CheckCatalogComplete(findings);   // A1
            CheckPrefabWiring(findings);      // A2
            CheckSerializedNames(findings);   // A3
            CheckLegacyNames(findings);       // A4
            CheckMixerGroups(findings);       // A5
            CheckProvenance(findings);        // A6
            CheckImportPolicy(findings);      // A7
            CheckCodeLiterals(findings);      // A8
            CheckNameContract(findings);      // A9
            return findings;
        }

        /// <summary>A1 — los 34 archivos del catálogo existen y no sobra ninguno.</summary>
        private static void CheckCatalogComplete(List<string> findings)
        {
            HashSet<string> music = ClipFileNames(MusicDir);
            HashSet<string> sfx = ClipFileNames(SfxDir);

            foreach (string id in AudioCatalog.MusicIds)
                if (!music.Contains(id))
                    findings.Add("A1 falta música: " + MusicDir + "/" + id);

            foreach (string id in AudioCatalog.SfxIds)
                foreach (string file in AudioCatalog.VariantsOf(id))
                    if (!sfx.Contains(file))
                        findings.Add("A1 falta SFX: " + SfxDir + "/" + file);

            var expectedSfx = new HashSet<string>(
                AudioCatalog.SfxIds.SelectMany(AudioCatalog.VariantsOf), StringComparer.Ordinal);

            foreach (string name in music.Where(n => !AudioCatalog.MusicIds.Contains(n)))
                findings.Add("A1 sobra en música: " + MusicDir + "/" + name);
            foreach (string name in sfx.Where(n => !expectedSfx.Contains(n)))
                findings.Add("A1 sobra en SFX: " + SfxDir + "/" + name);
        }

        /// <summary>A2 — Music.prefab tiene los 34 clips del catálogo y nada fuera de él.</summary>
        private static void CheckPrefabWiring(List<string> findings)
        {
            var prefab = AssetDatabase.LoadAssetAtPath<GameObject>(MusicPrefabPath);
            if (prefab == null)
            {
                findings.Add("A2 no se pudo cargar " + MusicPrefabPath);
                return;
            }

            var playback = prefab.GetComponent<UnityAudioPlayback>();
            if (playback == null)
            {
                findings.Add("A2 " + MusicPrefabPath + " no tiene UnityAudioPlayback");
                return;
            }

            var assigned = new HashSet<string>(StringComparer.Ordinal);
            var serialized = new SerializedObject(playback);
            AddClipNames(serialized.FindProperty("musicClips"), assigned);
            AddClipNames(serialized.FindProperty("sfxClips"), assigned);

            foreach (string id in AudioCatalog.MusicIds)
                if (!assigned.Contains(id))
                    findings.Add("A2 prefab sin clip de música: " + id);

            foreach (string id in AudioCatalog.SfxIds)
                foreach (string file in AudioCatalog.VariantsOf(id))
                    if (!assigned.Contains(file))
                        findings.Add("A2 prefab sin clip de SFX: " + file);

            var catalogFiles = new HashSet<string>(StringComparer.Ordinal);
            foreach (string id in AudioCatalog.MusicIds) catalogFiles.Add(id);
            foreach (string id in AudioCatalog.SfxIds)
                foreach (string file in AudioCatalog.VariantsOf(id)) catalogFiles.Add(file);

            List<string> extra = assigned.Where(n => !catalogFiles.Contains(n)).OrderBy(n => n).ToList();
            if (extra.Count > 0)
                findings.Add("A2 prefab con " + extra.Count + " clips fuera del catálogo: " + string.Join(", ", extra));
        }

        /// <summary>A3 — todo sfxName/music serializado en escenas y prefabs es un ID del catálogo.</summary>
        private static void CheckSerializedNames(List<string> findings)
        {
            var unknown = new Dictionary<string, NamedEntry>(StringComparer.Ordinal);
            var counts = new Dictionary<string, int>(StringComparer.Ordinal);

            foreach (var entry in SerializedNames())
            {
                if (AudioCatalog.IsKnown(entry.Value)) continue;
                if (!unknown.ContainsKey(entry.Value)) unknown[entry.Value] = entry;
                counts[entry.Value] = counts.TryGetValue(entry.Value, out int n) ? n + 1 : 1;
            }

            foreach (var pair in unknown)
                findings.Add(string.Format("A3 '{0}' no es un ID del catálogo ({1} usos, p.ej. {2}:{3})",
                    pair.Key, counts[pair.Key], pair.Value.Path, pair.Value.Line));
        }

        /// <summary>A4 — ningún call site conserva un nombre legacy.</summary>
        private static void CheckLegacyNames(List<string> findings)
        {
            var first = new Dictionary<string, NamedEntry>(StringComparer.Ordinal);
            var counts = new Dictionary<string, int>(StringComparer.Ordinal);

            foreach (var entry in SerializedNames().Concat(CodeLiterals()))
            {
                if (!IsLegacy(entry.Value)) continue;
                if (!first.ContainsKey(entry.Value)) first[entry.Value] = entry;
                counts[entry.Value] = counts.TryGetValue(entry.Value, out int n) ? n + 1 : 1;
            }

            foreach (var pair in first)
                findings.Add(string.Format("A4 el nombre legacy '{0}' sobrevive en {1} sitios (p.ej. {2}:{3})",
                    pair.Key, counts[pair.Key], pair.Value.Path, pair.Value.Line));
        }

        /// <summary>A5 — ninguna AudioSource (prefab o escena) queda sin grupo de mixer.</summary>
        private static void CheckMixerGroups(List<string> findings)
        {
            foreach (string file in YamlFiles())
            {
                string text = File.ReadAllText(file);
                foreach (Match block in AudioSourceBlock.Matches(text))
                {
                    Match group = MixerGroup.Match(block.Groups[1].Value);
                    if (!group.Success || group.Groups[1].Value == "0")
                        findings.Add("A5 " + Relative(file) + ": AudioSource con outputAudioMixerGroup = None");
                }
            }
        }

        /// <summary>A6 — provenance cubre el 100 % de los assets de audio.</summary>
        private static void CheckProvenance(List<string> findings)
        {
            List<string> assets = FilesUnder(AudioRoot, ClipExtensions).Select(Relative).ToList();
            if (assets.Count == 0) return; // todavía no hay assets que probar (S1b)

            string csv = FullPath(ProvenancePath);
            if (!File.Exists(csv))
            {
                findings.Add("A6 no existe " + ProvenancePath);
                return;
            }

            List<string> rows = File.ReadAllLines(csv).Skip(1).Where(l => l.Trim().Length > 0).ToList();
            foreach (string asset in assets)
                if (!rows.Any(row => row.IndexOf(asset, StringComparison.OrdinalIgnoreCase) >= 0))
                    findings.Add("A6 " + asset + " no tiene fila en " + ProvenancePath);
        }

        /// <summary>A7 — política de import D7, leída del AudioImporter.</summary>
        private static void CheckImportPolicy(List<string> findings)
        {
            foreach (string file in FilesUnder(AudioRoot, ClipExtensions))
            {
                string relative = Relative(file);
                var importer = AssetImporter.GetAtPath(relative) as AudioImporter;
                if (importer == null) continue;

                AudioImporterSampleSettings settings = importer.defaultSampleSettings;
                string name = IOPath.GetFileNameWithoutExtension(file);
                bool isMusic = AudioCatalog.MusicIds.Contains(name);
                bool isSfx = AudioCatalog.SfxIds.Any(id => AudioCatalog.VariantsOf(id).Contains(name));

                if (isMusic)
                {
                    var expectedLoad = AudioCatalog.IsLooping(name)
                        ? AudioClipLoadType.Streaming
                        : AudioClipLoadType.CompressedInMemory;
                    if (settings.loadType != expectedLoad)
                        findings.Add(string.Format("A7 {0}: Load Type {1}, se esperaba {2} (D7)", relative, settings.loadType, expectedLoad));
                    if (settings.compressionFormat != AudioCompressionFormat.Vorbis)
                        findings.Add(string.Format("A7 {0}: compresión {1}, se esperaba Vorbis", relative, settings.compressionFormat));
                    if (Math.Abs(settings.quality - 0.7f) > 0.01f)
                        findings.Add(string.Format("A7 {0}: quality {1}, se esperaba 0.70", relative, settings.quality));
                    if (settings.preloadAudioData)
                        findings.Add("A7 " + relative + ": preloadAudioData debe ser 0 en música");
                }
                else if (isSfx)
                {
                    if (settings.loadType != AudioClipLoadType.DecompressOnLoad)
                        findings.Add(string.Format("A7 {0}: Load Type {1}, se esperaba DecompressOnLoad", relative, settings.loadType));
                    if (settings.compressionFormat != AudioCompressionFormat.PCM)
                        findings.Add(string.Format("A7 {0}: compresión {1}, se esperaba PCM", relative, settings.compressionFormat));
                    if (!settings.preloadAudioData)
                        findings.Add("A7 " + relative + ": preloadAudioData debe ser 1 en SFX");
                    if (!importer.forceToMono)
                        findings.Add("A7 " + relative + ": forceToMono debe estar activo en SFX");
                }
            }
        }

        /// <summary>A8 — ningún PlaySfx("…")/PlayMusic("…") literal fuera del catálogo.</summary>
        private static void CheckCodeLiterals(List<string> findings)
        {
            var first = new Dictionary<string, NamedEntry>(StringComparer.Ordinal);
            var counts = new Dictionary<string, int>(StringComparer.Ordinal);

            foreach (var entry in CodeLiterals())
            {
                if (AudioCatalog.IsKnown(entry.Value)) continue;
                if (!first.ContainsKey(entry.Value)) first[entry.Value] = entry;
                counts[entry.Value] = counts.TryGetValue(entry.Value, out int n) ? n + 1 : 1;
            }

            foreach (var pair in first)
                findings.Add(string.Format("A8 '{0}' no es un ID del catálogo ({1} llamadas, p.ej. {2}:{3})",
                    pair.Key, counts[pair.Key], pair.Value.Path, pair.Value.Line));
        }

        /// <summary>A9 — contrato de nombre: minúsculas, sin espacios, sufijo único _01.._03 (bounce).</summary>
        private static void CheckNameContract(List<string> findings)
        {
            HashSet<string> catalogFiles = new HashSet<string>(StringComparer.Ordinal);
            foreach (string id in AudioCatalog.MusicIds) catalogFiles.Add(id);
            foreach (string id in AudioCatalog.SfxIds)
                foreach (string file in AudioCatalog.VariantsOf(id)) catalogFiles.Add(file);

            var byName = new Dictionary<string, List<string>>(StringComparer.Ordinal);
            foreach (string file in FilesUnder(AudioRoot, ClipExtensions))
            {
                string name = IOPath.GetFileNameWithoutExtension(file);
                if (!byName.TryGetValue(name, out var paths))
                    byName[name] = paths = new List<string>();
                paths.Add(Relative(file));
            }

            foreach (var pair in byName)
            {
                string name = pair.Key;

                if (!ContractName.IsMatch(name))
                    findings.Add("A9 '" + name + "' no cumple el contrato (minúsculas, sin espacios ni prefijo)");

                if (pair.Value.Count > 1)
                    findings.Add("A9 '" + name + "' está duplicado en " + string.Join(", ", pair.Value));

                if (catalogFiles.Contains(name)) continue;

                if (Regex.IsMatch(name, @"_v\d+$"))
                {
                    findings.Add("A9 '" + name + "' lleva un sufijo inventado (sólo se admite _01.._03 en sfx_ball_bounce)");
                    continue;
                }

                Match numeric = Regex.Match(name, @"_(\d+)$");
                if (numeric.Success)
                    findings.Add("A9 '" + name + "' lleva sufijo _" + numeric.Groups[1].Value
                        + " fuera del grupo de variantes de sfx_ball_bounce");
            }
        }

        // ------------------------------------------------------------------ helpers

        private struct NamedEntry
        {
            public string Path;
            public int Line;
            public string Value;
        }

        private static IEnumerable<NamedEntry> SerializedNames()
        {
            foreach (string file in YamlFiles())
            {
                string[] lines = File.ReadAllLines(file);
                for (int i = 0; i < lines.Length; i++)
                {
                    Match match = SerializedName.Match(lines[i]);
                    if (!match.Success) continue;
                    string value = match.Groups[1].Value;
                    if (value.Length == 0 || value == "0") continue;
                    yield return new NamedEntry { Path = Relative(file), Line = i + 1, Value = value };
                }
            }
        }

        private static IEnumerable<NamedEntry> CodeLiterals()
        {
            foreach (string file in FilesUnder(SourceRoot, "*.cs"))
            {
                string[] lines = File.ReadAllLines(file);
                for (int i = 0; i < lines.Length; i++)
                    foreach (Match match in CodeLiteral.Matches(lines[i]))
                        yield return new NamedEntry { Path = Relative(file), Line = i + 1, Value = match.Groups[1].Value };
            }
        }

        private static bool IsLegacy(string value)
        {
            if (LegacyNames.Contains(value)) return true;
            return value.StartsWith("Feed", StringComparison.Ordinal)
                || value.StartsWith("PowerUp", StringComparison.Ordinal);
        }

        private static void AddClipNames(SerializedProperty array, HashSet<string> names)
        {
            if (array == null || !array.isArray) return;
            for (int i = 0; i < array.arraySize; i++)
            {
                var clip = array.GetArrayElementAtIndex(i).objectReferenceValue as AudioClip;
                if (clip != null) names.Add(clip.name);
            }
        }

        private static int ExpectedFileCount()
        {
            return AudioCatalog.MusicIds.Length
                + AudioCatalog.SfxIds.Sum(id => AudioCatalog.VariantsOf(id).Count);
        }

        private static IEnumerable<string> YamlFiles()
        {
            return FilesUnder(SceneRoot, "*.unity").Concat(FilesUnder(PrefabRoot, "*.prefab"));
        }

        private static HashSet<string> ClipFileNames(string directory)
        {
            return new HashSet<string>(
                FilesUnder(directory, ClipExtensions).Select(IOPath.GetFileNameWithoutExtension),
                StringComparer.Ordinal);
        }

        private static List<string> FilesUnder(string directory, params string[] patterns)
        {
            var files = new List<string>();
            string root = FullPath(directory);
            if (!Directory.Exists(root)) return files;
            foreach (string pattern in patterns)
                files.AddRange(Directory.GetFiles(root, pattern, SearchOption.AllDirectories));
            return files;
        }

        private static string FullPath(string relative)
        {
            string projectRoot = IOPath.GetDirectoryName(Application.dataPath);
            return IOPath.Combine(projectRoot, relative.Replace('/', IOPath.DirectorySeparatorChar));
        }

        private static string Relative(string fullPath)
        {
            string root = IOPath.GetDirectoryName(Application.dataPath).Replace('\\', '/');
            return fullPath.Replace('\\', '/').Substring(root.Length + 1);
        }
    }
}
#endif
