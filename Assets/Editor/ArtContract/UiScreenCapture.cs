// UiScreenCapture: gate de captura de estados para pantallas del Screen Kit v1 (v1.5).
//
// v1.5 (overrides de captura por estado; aditivo, solo target escena `.unity`): un estado puede
// declarar `sizes` (WxH propios; pisa `capture.sizes` para ese estado; `-uiScreenSizes` sigue
// pisando todo) y `layout` {scaler [W,H], letterbox [w,h], rects [{go, rect_file_id, anchorMin?,
// anchorMax?, anchoredPosition?, sizeDelta?, rotZ?}], sprites [{go, file_id, sprite_path}]}.
// El layout se aplica EN MEMORIA solo para ese estado y se restaura al terminar el estado
// (try/finally): CanvasScaler.referenceResolution de todos los scalers de la escena, campos x/y
// de todos los LetterBoxer, campos del RectTransform (rotZ ausente = NaN en el DTO = no se toca
// la rotacion) e Image.sprite cargado con AssetDatabase.LoadAssetAtPath<Sprite>(sprite_path).
// Los estados sin `sizes`/`layout` capturan igual que en v1.2/v1.4.
//
// v1.3 (target .prefab; aditivo, el flujo escena v1.2 queda intacto): si el contrato declara
// `scene` terminado en `.prefab`, `CapturePrefab` captura en una escena temporal EN MEMORIA
// (`EditorSceneManager.NewScene(EmptyScene, Single)`, nunca SaveScene/SaveAssets): camara
// ortografica solid color (`capture.stage.background`, default ink) en (0,0,-1.428), Canvas
// ScreenSpaceCamera (plane 100, sortingOrder 51, CanvasScaler 900x1900 match 0, GraphicRaycaster),
// backdrop opcional `StageBackdrop` full-stretch con Image de `pieces[].output` + AspectRatioFitter
// EnvelopeParent `px[0]/px[1]`, instancia NO destructiva del prefab (`PrefabUtility.InstantiatePrefab`)
// bajo el Canvas. Los estados usan paths root-inclusive (`show`/`hide` = strings; `place` =
// `{go: <path>, anchoredPosition: [x, y]}`) acumulativos sobre la instancia. El render reutiliza
// `RenderState`/`EnsureAspectFitters`; `finally` restaura lo tocado y reabre la escena de origen
// (o una escena vacia si no habia ninguna).
//
// Por que existe: una pantalla con dos estados apilados (Splash: opening 438133300 arriba y
// login 1874291165 abajo) no se prueba con hashes de captura (DRL-4): la GPU y el frame cambian
// los pixeles. Se congela un baseline por estado y tamano, y `check_screen.py --captures`
// compara con tolerancia + probes semanticos de color medidos en el contrato.
//
// Metodo (declarado, porque es lo que hace honesta la captura):
//   1. Lee el contrato `Docs/art/screens/<screen>.md` (unico bloque ```json) con JsonUtility
//      sobre un subconjunto minimo: `scene`, `capture.sizes` ("WxH"), `capture.states`
//      ([{id, show[], hide[], place[]?}]), `capture.fresh_dir`, `capture.baseline_dir`. Los
//      probes los evalua el gate Python; aca no se tocan.
//   2. Abre la escena del contrato en Single e indexa TODOS los GameObjects y RectTransforms de
//      la escena por fileID del YAML (`GlobalObjectId.targetObjectId`, solo objetos de escena:
//      `targetPrefabId == 0`). v1.2: `show`/`hide` aceptan cualquier GO (root o descendiente).
//   3. Por estado (acumulativo): prende `show`, apaga `hide` y aplica `place` opcional
//      (`{go, rect_file_id, anchoredPosition:[x,y]}` fija RectTransform.anchoredPosition en
//      memoria; el RT debe pertenecer al GO). Por tamano: RenderTexture WxH ARGB32 depth 24 en
//      la camara del canvas mostrado (`worldCamera`, resuelto por GO/padre/hijos),
//      `Canvas.ForceUpdateCanvases()` + `LayoutRebuilder.ForceRebuildLayoutImmediate`, verifica
//      cada AspectRatioFitter activo (si el rect no cumple el aspecto, lo re-habilita en
//      memoria; si sigue mal -> falla con `FITTER-NOT-UPDATED <state> <W>x<H>` y no se escribe
//      esa captura), `camera.Render()`, `ReadPixels` -> Texture2D RGBA32 -> `EncodeToPNG`.
//   4. Escribe `<fresh_dir o baseline_dir>/<state>_<W>x<H>.png`.
//
// Reglas duras:
//   * Nunca `ScreenCapture` ni el Game view: la resolucion la manda el contrato.
//   * Solo lectura sobre `Assets/`: nunca SaveScene, nunca AssetDatabase.SaveAssets. Al terminar
//     restaura lo tocado en memoria (activeSelf de cada GO tocado, anchoredPosition de cada RT
//     tocado, enabled de cada AspectRatioFitter) y reabre la escena de origen desde disco.
//   * Se niega a correr en play mode, compilando o con una escena sucia (exit 3).
//   * Un PNG uniforme (menos de 2 colores) es fallo: un bitmap limpio no es una captura.
//   * Retrocompatible con contratos v1.1: ids root y sin `place` capturan igual que antes.
//
// Exit codes: 0 PASS / 1 error de captura (contrato, root, camara, fitter, uniforme, E/S) /
//             3 estado del editor (play mode, compilando, escena sucia) / 5 excepcion.
//
// Uso:
//   Tools > Art Contract > Screen capture > Capture splash (two states)   [frescas a Temp/]
//   Tools > Art Contract > Screen capture > Capture screens (fresh)       [todos los contratos]
//   Unity -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen
//       -uiScreen <screen> [-uiScreenBaseline] [-uiScreenSizes "900x1900,900x1600,900x1950"]

#if UNITY_EDITOR
using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Text;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.UI;
using Debug = UnityEngine.Debug;

namespace DarkVoid.ArtContract
{
    /// <summary>Subconjunto del contrato que JsonUtility puede parsear (ignora el resto).</summary>
    [Serializable]
    public sealed class UiScreenContractSlice
    {
        public string scene;
        public UiScreenCaptureSpec capture;
    }

    [Serializable]
    public sealed class UiScreenCaptureSpec
    {
        public string fresh_dir;
        public string baseline_dir;
        public string[] sizes;
        public UiScreenCaptureState[] states;
    }

    /// <summary>v1.2: override de anchoredPosition en memoria para un estado de captura.</summary>
    [Serializable]
    public sealed class UiScreenCapturePlace
    {
        public int go;
        public int rect_file_id;
        public float[] anchoredPosition;
    }

    /// <summary>v1.5: override de RectTransform dentro de `state.layout.rects` (modo escena).</summary>
    [Serializable]
    public sealed class UiScreenCaptureLayoutRect
    {
        public int go;
        public int rect_file_id;
        public float[] anchorMin;
        public float[] anchorMax;
        public float[] anchoredPosition;
        public float[] sizeDelta;
        /// <summary>Ausente en el JSON = NaN (no se toca la rotacion); presente = grados Z.</summary>
        public float rotZ = float.NaN;
    }

    /// <summary>v1.5: override de Image.sprite por path dentro de `state.layout.sprites`.</summary>
    [Serializable]
    public sealed class UiScreenCaptureLayoutSprite
    {
        public int go;
        public int file_id;
        public string sprite_path;
    }

    /// <summary>v1.5: overrides de layout en memoria por estado (solo target escena).</summary>
    [Serializable]
    public sealed class UiScreenCaptureLayout
    {
        public float[] scaler;
        public float[] letterbox;
        public UiScreenCaptureLayoutRect[] rects;
        public UiScreenCaptureLayoutSprite[] sprites;
    }

    [Serializable]
    public sealed class UiScreenCaptureState
    {
        public string id;
        public int[] show;
        public int[] hide;
        public UiScreenCapturePlace[] place;
        public string[] sizes;
        public UiScreenCaptureLayout layout;
    }

    /// <summary>v1.3: pieza declarada por el contrato (id/output/px) para el stage de captura.</summary>
    [Serializable]
    public sealed class UiScreenCapturePiece
    {
        public string id;
        public string output;
        public int[] px;
    }

    /// <summary>v1.3: stage canonico de captura en modo prefab (`backdrop_piece?`, `background?`).</summary>
    [Serializable]
    public sealed class UiScreenCaptureStage
    {
        public string backdrop_piece;
        public float[] background;
    }

    /// <summary>v1.3: override de anchoredPosition por path de jerarquia (target .prefab).</summary>
    [Serializable]
    public sealed class UiScreenCapturePrefabPlace
    {
        public string go;
        public float[] anchoredPosition;
        public int rect_file_id;
    }

    /// <summary>v1.3: estado de captura en modo prefab (show/hide por path, place por path).</summary>
    [Serializable]
    public sealed class UiScreenCapturePrefabState
    {
        public string id;
        public string[] show;
        public string[] hide;
        public UiScreenCapturePrefabPlace[] place;
        public string[] sizes;
        /// <summary>
        /// v1.5: prohibido en modo prefab; se declara solo para rechazarlo con mensaje.
        /// JsonUtility lo materializa no-null aunque el JSON no traiga `layout`: la presencia
        /// se evalua con HasDeclaredLayout (miembros no-null), nunca con != null.
        /// </summary>
        public UiScreenCaptureLayout layout;
    }

    [Serializable]
    public sealed class UiScreenCapturePrefabSpec
    {
        public string fresh_dir;
        public string baseline_dir;
        public string[] sizes;
        public UiScreenCaptureStage stage;
        public UiScreenCapturePrefabState[] states;
    }

    /// <summary>v1.3: sonda minima para leer `scene` sin tocar el resto del bloque json.</summary>
    [Serializable]
    public sealed class UiScreenContractSceneProbe
    {
        public string scene;
    }

    /// <summary>v1.3: subconjunto del contrato cuando `scene` es un `.prefab`.</summary>
    [Serializable]
    public sealed class UiScreenContractPrefabSlice
    {
        public string scene;
        public UiScreenCapturePiece[] pieces;
        public UiScreenCapturePrefabSpec capture;
    }

    public static class UiScreenCapture
    {
        public const string ScreenRoot = "Docs/art/screens";
        public const string MenuRoot = "Tools/Art Contract/Screen capture/";
        public const string MenuSplash = MenuRoot + "Capture splash (two states)";
        public const string MenuAll = MenuRoot + "Capture screens (fresh)";
        public const double AspectTolerance = 0.01;

        sealed class Size
        {
            public int W;
            public int H;

            public string Label
            {
                get { return W.ToString(CultureInfo.InvariantCulture) + "x" + H.ToString(CultureInfo.InvariantCulture); }
            }
        }

        // -------------------------------------------------------------- entrypoints

        [MenuItem(MenuSplash, false, 2210)]
        public static void CaptureSplashMenu()
        {
            int code = Capture("splash", false, null);
            Log("captura splash (frescas) terminada · exit " + code);
        }

        /// <summary>Captura fresca de todos los contratos de `Docs/art/screens/*.md` (uno por archivo).</summary>
        [MenuItem(MenuAll, false, 2209)]
        public static void CaptureAllScreensMenu()
        {
            string root = ProjectRoot();
            string dir = System.IO.Path.Combine(root, ScreenRoot);
            string[] files = Directory.GetFiles(dir, "*.md", SearchOption.TopDirectoryOnly);
            Array.Sort(files, StringComparer.Ordinal);
            int captured = 0;
            int failures = 0;
            foreach (string file in files)
            {
                string screen = System.IO.Path.GetFileNameWithoutExtension(file);
                int code = Capture(screen, false, null);
                if (code == 3)
                {
                    Log("captura " + screen + ": editor ocupado (exit 3), se corta la corrida");
                    break;
                }
                if (code == 0)
                {
                    captured++;
                    continue;
                }
                failures++;
                Log("captura " + screen + " termino con exit " + code);
            }
            Log("capturas frescas terminadas · " + captured + " ok, " + failures + " fallo(s)");
        }

        /// <summary>Entrypoint de `-executeMethod`; en batch sale con el exit code de la corrida.</summary>
        public static void BatchCaptureScreen()
        {
            string screen = null;
            string sizes = null;
            bool baseline = false;
            string[] args = Environment.GetCommandLineArgs();
            for (int i = 0; i < args.Length; i++)
            {
                string arg = args[i];
                if (string.Equals(arg, "-uiScreen", StringComparison.Ordinal) && i + 1 < args.Length)
                {
                    screen = args[++i];
                }
                else if (string.Equals(arg, "-uiScreenBaseline", StringComparison.Ordinal))
                {
                    baseline = true;
                }
                else if (string.Equals(arg, "-uiScreenSizes", StringComparison.Ordinal) && i + 1 < args.Length)
                {
                    sizes = args[++i];
                }
            }
            int code;
            if (string.IsNullOrEmpty(screen))
            {
                Log("falta -uiScreen <screen> (ej. -uiScreen splash)");
                code = 1;
            }
            else
            {
                code = Capture(screen, baseline, sizes);
            }
            if (Application.isBatchMode)
            {
                EditorApplication.Exit(code);
            }
        }

        /// <summary>
        /// Captura las combinaciones estado x tamano del contrato de <paramref name="screen"/>.
        /// <paramref name="baseline"/> escribe en `capture.baseline_dir`; si no, en
        /// `capture.fresh_dir`. <paramref name="sizesOverride"/> ("900x1600,900x1950") pisa
        /// `capture.sizes`. Devuelve el exit code de la corrida.
        /// </summary>
        public static int Capture(string screen, bool baseline, string sizesOverride)
        {
            if (EditorApplication.isPlayingOrWillChangePlaymode)
            {
                Log("REFUSED: no se captura en play mode (el editor no bombea frames y el frame "
                    + "cambiaria la captura). Salir de play mode y reintentar.");
                return 3;
            }
            if (EditorApplication.isCompiling || EditorApplication.isUpdating)
            {
                Log("REFUSED: el editor esta compilando o importando; reintentar cuando termine.");
                return 3;
            }
            int dirty = DirtySceneCode();
            if (dirty != 0)
            {
                return dirty;
            }

            string root = ProjectRoot();
            string label = ScreenRoot + "/" + (screen ?? string.Empty) + ".md";
            string contractPath = System.IO.Path.Combine(root, label);
            if (!File.Exists(contractPath))
            {
                Log("FALLA contrato: falta " + label);
                return 1;
            }
            // v1.3: bifurcacion por target. Un contrato con `scene` .prefab va a CapturePrefab;
            // cualquier otro sigue el flujo escena v1.2 sin cambios.
            string contractJson;
            try
            {
                contractJson = ExtractJsonBlock(File.ReadAllText(contractPath, Encoding.UTF8), label);
            }
            catch (Exception error)
            {
                Log("FALLA contrato: " + error.Message);
                return 1;
            }
            string probeScene;
            try
            {
                probeScene = ReadSceneProbe(contractJson, label);
            }
            catch (Exception error)
            {
                Log("FALLA contrato: " + error.Message);
                return 1;
            }
            if (!string.IsNullOrEmpty(probeScene)
                && probeScene.EndsWith(".prefab", StringComparison.OrdinalIgnoreCase))
            {
                return CapturePrefab(contractJson, label, screen, root, baseline, sizesOverride);
            }

            UiScreenContractSlice contract;
            try
            {
                contract = ReadContract(contractPath, label);
            }
            catch (Exception error)
            {
                Log("FALLA contrato: " + error.Message);
                return 1;
            }
            string sceneProblem;
            if (!ValidateContract(contract, root, out sceneProblem))
            {
                Log("FALLA contrato " + label + ": " + sceneProblem);
                return 1;
            }
            string[] sizeTexts = sizesOverride != null
                ? sizesOverride.Split(new[] { ',' }, StringSplitOptions.RemoveEmptyEntries)
                : contract.capture.sizes;
            List<Size> sizes;
            if (!ParseSizes(sizeTexts, out sizes, out sceneProblem))
            {
                Log("FALLA tamanos: " + sceneProblem);
                return 1;
            }
            string outRel = baseline ? contract.capture.baseline_dir : contract.capture.fresh_dir;
            string outDir;
            if (!ResolveOutputDir(root, outRel, out outDir, out sceneProblem))
            {
                Log("FALLA salida: " + sceneProblem);
                return 1;
            }

            string scenePath = contract.scene;
            string sceneAbsolute = System.IO.Path.Combine(root, scenePath);
            if (!File.Exists(sceneAbsolute))
            {
                Log("FALLA escena: no existe " + scenePath);
                return 1;
            }
            try
            {
                Directory.CreateDirectory(outDir);
            }
            catch (Exception error)
            {
                Log("FALLA salida: no se pudo crear " + outRel + " (" + error.Message + ")");
                return 1;
            }

            string origin = SceneManager.GetActiveScene().path;
            var touchedGos = new Dictionary<GameObject, bool>();
            var touchedRects = new Dictionary<RectTransform, Vector2>();
            var fittersSnapshot = new List<KeyValuePair<AspectRatioFitter, bool>>();
            var written = new List<string>();
            int failures = 0;

            try
            {
                Scene scene = EditorSceneManager.OpenScene(scenePath, OpenSceneMode.Single);
                SnapshotFitters(scene, fittersSnapshot);
                Dictionary<int, GameObject> gos;
                Dictionary<int, RectTransform> rects;
                SceneIndex(scene, out gos, out rects);
                Dictionary<int, Image> images = ImageIndex(scene);
                bool perStateSizes = false;
                for (int s = 0; s < contract.capture.states.Length; s++)
                {
                    UiScreenCaptureState candidate = contract.capture.states[s];
                    if (candidate != null && candidate.sizes != null && candidate.sizes.Length > 0)
                    {
                        perStateSizes = true;
                    }
                }

                Log("captura " + screen + ": escena " + scenePath + " · " + contract.capture.states.Length
                    + " estado(s) x " + (perStateSizes ? "tamanos por estado" : sizes.Count + " tamano(s)")
                    + " · salida " + outRel + (baseline ? " (baseline)" : " (fresca)"));

                foreach (UiScreenCaptureState state in contract.capture.states)
                {
                    string stateProblem;
                    if (!ApplyState(gos, rects, state, touchedGos, touchedRects, out stateProblem))
                    {
                        Log("FALLA estado " + state.id + ": " + stateProblem);
                        failures++;
                        continue;
                    }
                    List<Size> stateSizes;
                    if (!ResolveStateSizes(state.sizes, sizesOverride, contract.capture.sizes,
                        out stateSizes, out stateProblem))
                    {
                        Log("FALLA estado " + state.id + ": " + stateProblem);
                        failures++;
                        continue;
                    }
                    Canvas canvas;
                    Camera camera;
                    if (!ResolveCanvasAndCamera(gos, state, out canvas, out camera, out stateProblem))
                    {
                        Log("FALLA estado " + state.id + ": " + stateProblem);
                        failures++;
                        continue;
                    }

                    // v1.5: layout en memoria solo para este estado; se restaura al terminar.
                    LayoutTouch layoutTouch = new LayoutTouch();
                    try
                    {
                        if (HasDeclaredLayout(state.layout)
                            && !ApplyLayout(scene, gos, rects, images, state.layout, state.id,
                                layoutTouch, out stateProblem))
                        {
                            Log("FALLA estado " + state.id + ": " + stateProblem);
                            failures++;
                            continue;
                        }

                        foreach (Size size in stateSizes)
                        {
                            string file = state.id + "_" + size.Label + ".png";
                            string problem;
                            int colours;
                            byte[] png;
                            if (!RenderState(camera, canvas, state.id, size, out png, out colours, out problem))
                            {
                                Log("FALLA " + file + ": " + problem);
                                failures++;
                                continue;
                            }
                            if (colours < 2)
                            {
                                Log("FALLA " + file + ": PNG uniforme (" + colours + " color): no es captura");
                                failures++;
                                continue;
                            }
                            string absoluteOut = System.IO.Path.Combine(outDir, file);
                            try
                            {
                                File.WriteAllBytes(absoluteOut, png);
                            }
                            catch (Exception error)
                            {
                                Log("FALLA " + file + ": no se pudo escribir (" + error.Message + ")");
                                failures++;
                                continue;
                            }
                            written.Add(file);
                            Log("CAPTURA " + file + " · " + size.Label + " · " + colours + " colores · "
                                + outRel + "/" + file);
                        }
                    }
                    finally
                    {
                        RestoreLayout(layoutTouch);
                    }
                }
            }
            catch (Exception error)
            {
                Log("EXCEPCION: " + error.GetType().Name + ": " + error.Message);
                return 5;
            }
            finally
            {
                Restore(touchedGos, touchedRects, fittersSnapshot);
                Reload(origin);
            }

            Log("RESULTADO " + (failures == 0 ? "PASS" : "FAIL") + " (" + written.Count
                + " capturas, " + failures + " fallos) · " + outRel);
            return failures == 0 ? 0 : 1;
        }

        // ------------------------------------------------------------ prefab v1.3

        /// <summary>Lee solo `scene` del bloque json para decidir el target (escena o prefab).</summary>
        static string ReadSceneProbe(string json, string label)
        {
            UiScreenContractSceneProbe probe;
            try
            {
                probe = JsonUtility.FromJson<UiScreenContractSceneProbe>(json);
            }
            catch (Exception error)
            {
                throw new InvalidOperationException(label + ": bloque json ilegible (" + error.Message + ")");
            }
            return probe != null ? probe.scene : null;
        }

        /// <summary>
        /// v1.3: captura de un contrato con target `.prefab` en una escena temporal en memoria.
        /// Stage canonico: camara ortografica + Canvas ScreenSpaceCamera (900x1900 match 0, plane
        /// 100, order 51, GraphicRaycaster) + backdrop opcional `StageBackdrop` (Image + fitter
        /// EnvelopeParent) + instancia no destructiva del prefab. Nunca SaveScene/SaveAssets.
        /// </summary>
        static int CapturePrefab(string json, string label, string screen, string root,
            bool baseline, string sizesOverride)
        {
            UiScreenContractPrefabSlice contract;
            try
            {
                contract = JsonUtility.FromJson<UiScreenContractPrefabSlice>(json);
            }
            catch (Exception error)
            {
                Log("FALLA contrato: " + label + ": bloque json ilegible (" + error.Message + ")");
                return 1;
            }
            if (contract == null || contract.capture == null)
            {
                Log("FALLA contrato " + label + ": falta capture");
                return 1;
            }
            string problem;
            if (!ValidatePrefabContract(contract, root, out problem))
            {
                Log("FALLA contrato " + label + ": " + problem);
                return 1;
            }
            string[] sizeTexts = sizesOverride != null
                ? sizesOverride.Split(new[] { ',' }, StringSplitOptions.RemoveEmptyEntries)
                : contract.capture.sizes;
            List<Size> sizes;
            if (!ParseSizes(sizeTexts, out sizes, out problem))
            {
                Log("FALLA tamanos: " + problem);
                return 1;
            }
            string outRel = baseline ? contract.capture.baseline_dir : contract.capture.fresh_dir;
            string outDir;
            if (!ResolveOutputDir(root, outRel, out outDir, out problem))
            {
                Log("FALLA salida: " + problem);
                return 1;
            }
            string prefabPath = contract.scene;
            if (!File.Exists(System.IO.Path.Combine(root, prefabPath)))
            {
                Log("FALLA prefab: no existe " + prefabPath);
                return 1;
            }
            try
            {
                Directory.CreateDirectory(outDir);
            }
            catch (Exception error)
            {
                Log("FALLA salida: no se pudo crear " + outRel + " (" + error.Message + ")");
                return 1;
            }

            string origin = SceneManager.GetActiveScene().path;
            var touchedGos = new Dictionary<GameObject, bool>();
            var touchedRects = new Dictionary<RectTransform, Vector2>();
            var fittersSnapshot = new List<KeyValuePair<AspectRatioFitter, bool>>();
            var written = new List<string>();
            int failures = 0;

            try
            {
                EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
                Camera stageCamera = BuildStageCamera(contract.capture.stage);
                Canvas stageCanvas = BuildStageCanvas(stageCamera);
                string backdropId = contract.capture.stage != null
                    ? contract.capture.stage.backdrop_piece : null;
                if (!string.IsNullOrEmpty(backdropId))
                {
                    UiScreenCapturePiece backdropPiece = FindPiece(contract, backdropId);
                    string backdropProblem = null;
                    if (backdropPiece == null
                        || !BuildStageBackdrop(stageCanvas, backdropPiece, fittersSnapshot, out backdropProblem))
                    {
                        Log("FALLA stage: " + (backdropProblem
                            ?? ("stage backdrop pieza desconocida: " + backdropId)));
                        return 1;
                    }
                }
                GameObject asset = AssetDatabase.LoadAssetAtPath<GameObject>(prefabPath);
                if (asset == null)
                {
                    Log("FALLA prefab: no se pudo cargar " + prefabPath);
                    return 1;
                }
                GameObject instance = PrefabUtility.InstantiatePrefab(asset, stageCanvas.transform) as GameObject;
                if (instance == null)
                {
                    Log("FALLA prefab: InstantiatePrefab devolvio null para " + prefabPath);
                    return 1;
                }
                Dictionary<string, GameObject> gos;
                Dictionary<string, RectTransform> rects;
                string indexProblem;
                if (!IndexPaths(instance, out gos, out rects, out indexProblem))
                {
                    Log("FALLA prefab: " + indexProblem);
                    return 1;
                }

                Log("captura " + screen + ": prefab " + prefabPath + " · stage backdrop "
                    + (string.IsNullOrEmpty(backdropId) ? "none" : backdropId) + " · "
                    + contract.capture.states.Length + " estado(s) x " + sizes.Count
                    + " tamano(s) · salida " + outRel + (baseline ? " (baseline)" : " (fresca)"));

                foreach (UiScreenCapturePrefabState state in contract.capture.states)
                {
                    string stateProblem;
                    if (!ApplyPrefabState(gos, rects, state, touchedGos, touchedRects, out stateProblem))
                    {
                        Log("FALLA estado " + state.id + ": " + stateProblem);
                        failures++;
                        continue;
                    }
                    List<Size> stateSizes;
                    if (!ResolveStateSizes(state.sizes, sizesOverride, contract.capture.sizes,
                        out stateSizes, out stateProblem))
                    {
                        Log("FALLA estado " + state.id + ": " + stateProblem);
                        failures++;
                        continue;
                    }
                    foreach (Size size in stateSizes)
                    {
                        string file = state.id + "_" + size.Label + ".png";
                        int colours;
                        byte[] png;
                        if (!RenderState(stageCamera, stageCanvas, state.id, size, out png, out colours,
                            out stateProblem))
                        {
                            Log("FALLA " + file + ": " + stateProblem);
                            failures++;
                            continue;
                        }
                        if (colours < 2)
                        {
                            Log("FALLA " + file + ": PNG uniforme (" + colours + " color): no es captura");
                            failures++;
                            continue;
                        }
                        string absoluteOut = System.IO.Path.Combine(outDir, file);
                        try
                        {
                            File.WriteAllBytes(absoluteOut, png);
                        }
                        catch (Exception error)
                        {
                            Log("FALLA " + file + ": no se pudo escribir (" + error.Message + ")");
                            failures++;
                            continue;
                        }
                        written.Add(file);
                        Log("CAPTURA " + file + " · " + size.Label + " · " + colours + " colores · "
                            + outRel + "/" + file);
                    }
                }
            }
            catch (Exception error)
            {
                Log("EXCEPCION: " + error.GetType().Name + ": " + error.Message);
                return 5;
            }
            finally
            {
                Restore(touchedGos, touchedRects, fittersSnapshot);
                RestoreOrigin(origin);
            }

            Log("RESULTADO " + (failures == 0 ? "PASS" : "FAIL") + " (" + written.Count
                + " capturas, " + failures + " fallos) · " + outRel);
            return failures == 0 ? 0 : 1;
        }

        static bool ValidatePrefabContract(UiScreenContractPrefabSlice contract, string root,
            out string problem)
        {
            problem = null;
            if (contract.scene == null
                || !contract.scene.EndsWith(".prefab", StringComparison.OrdinalIgnoreCase))
            {
                problem = "scene debe ser un path .prefab";
                return false;
            }
            UiScreenCapturePrefabSpec capture = contract.capture;
            if (string.IsNullOrEmpty(capture.fresh_dir) || string.IsNullOrEmpty(capture.baseline_dir))
            {
                problem = "capture.fresh_dir y capture.baseline_dir son obligatorios";
                return false;
            }
            if (capture.sizes == null || capture.sizes.Length == 0)
            {
                problem = "capture.sizes vacio";
                return false;
            }
            if (capture.states == null || capture.states.Length == 0)
            {
                problem = "capture.states vacio";
                return false;
            }
            if (capture.stage == null)
            {
                problem = "capture.stage es obligatorio con target .prefab";
                return false;
            }
            if (capture.stage.background != null)
            {
                if (capture.stage.background.Length != 3)
                {
                    problem = "capture.stage.background debe tener 3 numeros";
                    return false;
                }
                for (int c = 0; c < capture.stage.background.Length; c++)
                {
                    float value = capture.stage.background[c];
                    if (float.IsNaN(value) || float.IsInfinity(value) || value < 0f || value > 1f)
                    {
                        problem = "capture.stage.background[" + c + "] debe estar en 0..1";
                        return false;
                    }
                }
            }
            if (contract.pieces == null || contract.pieces.Length == 0)
            {
                problem = "pieces vacio";
                return false;
            }
            var pieceIds = new HashSet<string>();
            for (int i = 0; i < contract.pieces.Length; i++)
            {
                UiScreenCapturePiece piece = contract.pieces[i];
                if (piece == null || string.IsNullOrEmpty(piece.id) || string.IsNullOrEmpty(piece.output))
                {
                    problem = "pieces[" + i + "] requiere id y output";
                    return false;
                }
                if (piece.px == null || piece.px.Length != 2 || piece.px[0] <= 0 || piece.px[1] <= 0)
                {
                    problem = "pieces[" + i + "].px debe ser [width, height] positivo";
                    return false;
                }
                if (!pieceIds.Add(piece.id))
                {
                    problem = "pieces[" + i + "].id duplicado: " + piece.id;
                    return false;
                }
            }
            if (!string.IsNullOrEmpty(capture.stage.backdrop_piece))
            {
                UiScreenCapturePiece backdrop = FindPiece(contract, capture.stage.backdrop_piece);
                if (backdrop == null)
                {
                    problem = "capture.stage.backdrop_piece desconocido: " + capture.stage.backdrop_piece;
                    return false;
                }
                if (!File.Exists(System.IO.Path.Combine(root, backdrop.output)))
                {
                    problem = "capture.stage.backdrop_piece output no existe: " + backdrop.output;
                    return false;
                }
            }
            for (int i = 0; i < capture.states.Length; i++)
            {
                UiScreenCapturePrefabState state = capture.states[i];
                if (state == null || string.IsNullOrEmpty(state.id))
                {
                    problem = "capture.states[" + i + "].id vacio";
                    return false;
                }
                for (int c = 0; c < state.id.Length; c++)
                {
                    char ch = state.id[c];
                    bool ok = (ch >= 'a' && ch <= 'z') || (ch >= '0' && ch <= '9') || ch == '_' || ch == '-';
                    if (!ok)
                    {
                        problem = "capture.states[" + i + "].id tiene caracteres fuera de [a-z0-9_-]: "
                            + state.id;
                        return false;
                    }
                }
                if ((state.show == null || state.show.Length == 0)
                    && (state.hide == null || state.hide.Length == 0))
                {
                    problem = "capture.states[" + i + "] no declara show ni hide";
                    return false;
                }
                string sizeProblem = ValidateStateSizes(state.sizes, "capture.states[" + i + "].sizes");
                if (sizeProblem != null)
                {
                    problem = sizeProblem;
                    return false;
                }
                if (HasDeclaredLayout(state.layout))
                {
                    problem = "capture.states[" + i
                        + "].layout solo se declara con target .unity (modo escena)";
                    return false;
                }
                string listProblem = ValidatePathList(state.show, "capture.states[" + i + "].show");
                if (listProblem == null)
                {
                    listProblem = ValidatePathList(state.hide, "capture.states[" + i + "].hide");
                }
                if (listProblem != null)
                {
                    problem = listProblem;
                    return false;
                }
                if (state.place != null)
                {
                    var seenPaths = new HashSet<string>();
                    for (int p = 0; p < state.place.Length; p++)
                    {
                        UiScreenCapturePrefabPlace place = state.place[p];
                        string where = "capture.states[" + i + "].place[" + p + "]";
                        if (place == null)
                        {
                            problem = where + " es null";
                            return false;
                        }
                        if (place.rect_file_id != 0)
                        {
                            problem = where + ".rect_file_id no se usa con target .prefab (place usa go: path)";
                            return false;
                        }
                        if (string.IsNullOrEmpty(place.go))
                        {
                            problem = where + ".go debe ser un path no vacio";
                            return false;
                        }
                        if (!seenPaths.Add(place.go))
                        {
                            problem = where + ".go path duplicado: " + place.go;
                            return false;
                        }
                        if (place.anchoredPosition == null || place.anchoredPosition.Length != 2)
                        {
                            problem = where + ".anchoredPosition debe ser [x, y] (2 numeros)";
                            return false;
                        }
                        for (int c = 0; c < place.anchoredPosition.Length; c++)
                        {
                            float value = place.anchoredPosition[c];
                            if (float.IsNaN(value) || float.IsInfinity(value))
                            {
                                problem = where + ".anchoredPosition[" + c + "] no es finito";
                                return false;
                            }
                        }
                    }
                }
            }
            return true;
        }

        static string ValidatePathList(string[] paths, string where)
        {
            if (paths == null)
            {
                return null;
            }
            var seen = new HashSet<string>();
            for (int i = 0; i < paths.Length; i++)
            {
                if (string.IsNullOrEmpty(paths[i]))
                {
                    return where + "[" + i + "] debe ser un path no vacio";
                }
                if (!seen.Add(paths[i]))
                {
                    return where + "[" + i + "] path duplicado: " + paths[i];
                }
            }
            return null;
        }

        static UiScreenCapturePiece FindPiece(UiScreenContractPrefabSlice contract, string id)
        {
            if (contract.pieces == null)
            {
                return null;
            }
            for (int i = 0; i < contract.pieces.Length; i++)
            {
                UiScreenCapturePiece piece = contract.pieces[i];
                if (piece != null && string.Equals(piece.id, id, StringComparison.Ordinal))
                {
                    return piece;
                }
            }
            return null;
        }

        static Camera BuildStageCamera(UiScreenCaptureStage stage)
        {
            Color background = new Color(0.02f, 0.01f, 0.02f, 1f);
            if (stage != null && stage.background != null && stage.background.Length == 3)
            {
                background = new Color(stage.background[0], stage.background[1], stage.background[2], 1f);
            }
            GameObject go = new GameObject("StageCamera");
            Camera camera = go.AddComponent<Camera>();
            camera.clearFlags = CameraClearFlags.SolidColor;
            camera.backgroundColor = background;
            camera.orthographic = true;
            camera.orthographicSize = 10f;
            camera.nearClipPlane = 0.3f;
            camera.farClipPlane = 1000f;
            camera.cullingMask = -1;
            go.transform.position = new Vector3(0f, 0f, -1.428f);
            return camera;
        }

        static Canvas BuildStageCanvas(Camera camera)
        {
            GameObject go = new GameObject("StageCanvas", typeof(RectTransform));
            go.layer = 5;
            Canvas canvas = go.AddComponent<Canvas>();
            canvas.renderMode = RenderMode.ScreenSpaceCamera;
            canvas.worldCamera = camera;
            canvas.planeDistance = 100f;
            canvas.sortingOrder = 51;
            CanvasScaler scaler = go.AddComponent<CanvasScaler>();
            scaler.uiScaleMode = CanvasScaler.ScaleMode.ScaleWithScreenSize;
            scaler.referenceResolution = new Vector2(900f, 1900f);
            scaler.screenMatchMode = CanvasScaler.ScreenMatchMode.MatchWidthOrHeight;
            scaler.matchWidthOrHeight = 0f;
            GraphicRaycaster raycaster = go.AddComponent<GraphicRaycaster>();
            raycaster.ignoreReversedGraphics = true;
            raycaster.blockingObjects = GraphicRaycaster.BlockingObjects.None;
            return canvas;
        }

        static bool BuildStageBackdrop(Canvas canvas, UiScreenCapturePiece piece,
            List<KeyValuePair<AspectRatioFitter, bool>> fitters, out string problem)
        {
            problem = null;
            Sprite sprite = AssetDatabase.LoadAssetAtPath<Sprite>(piece.output);
            if (sprite == null)
            {
                problem = "stage backdrop sprite no encontrado: " + piece.output;
                return false;
            }
            GameObject go = new GameObject("StageBackdrop", typeof(RectTransform));
            go.layer = 5;
            go.transform.SetParent(canvas.transform, false);
            RectTransform rect = go.GetComponent<RectTransform>();
            rect.anchorMin = Vector2.zero;
            rect.anchorMax = Vector2.one;
            rect.anchoredPosition = Vector2.zero;
            rect.sizeDelta = Vector2.zero;
            rect.pivot = new Vector2(0.5f, 0.5f);
            Image image = go.AddComponent<Image>();
            image.sprite = sprite;
            image.color = Color.white;
            image.type = Image.Type.Simple;
            image.preserveAspect = false;
            image.raycastTarget = false;
            AspectRatioFitter fitter = go.AddComponent<AspectRatioFitter>();
            fitter.aspectMode = AspectRatioFitter.AspectMode.EnvelopeParent;
            fitter.aspectRatio = piece.px[0] / (float)piece.px[1];
            fitter.enabled = true;
            fitters.Add(new KeyValuePair<AspectRatioFitter, bool>(fitter, fitter.enabled));
            return true;
        }

        /// <summary>Indexa la instancia por path de jerarquia root-inclusive (nombres unicos).</summary>
        static bool IndexPaths(GameObject root, out Dictionary<string, GameObject> gos,
            out Dictionary<string, RectTransform> rects, out string problem)
        {
            gos = new Dictionary<string, GameObject>();
            rects = new Dictionary<string, RectTransform>();
            problem = null;
            Transform[] all = root.GetComponentsInChildren<Transform>(true);
            for (int i = 0; i < all.Length; i++)
            {
                Transform transform = all[i];
                if (transform == null)
                {
                    continue;
                }
                var parts = new List<string>();
                Transform cursor = transform;
                while (cursor != null)
                {
                    parts.Add(cursor.name);
                    if (cursor == root.transform)
                    {
                        break;
                    }
                    cursor = cursor.parent;
                }
                parts.Reverse();
                string path = string.Join("/", parts);
                if (gos.ContainsKey(path))
                {
                    problem = "path duplicado en la instancia del prefab: " + path;
                    return false;
                }
                gos[path] = transform.gameObject;
                RectTransform rect = transform as RectTransform;
                if (rect != null)
                {
                    rects[path] = rect;
                }
            }
            return true;
        }

        static bool ApplyPrefabState(Dictionary<string, GameObject> gos,
            Dictionary<string, RectTransform> rects, UiScreenCapturePrefabState state,
            Dictionary<GameObject, bool> touchedGos, Dictionary<RectTransform, Vector2> touchedRects,
            out string problem)
        {
            problem = null;
            if (state.show != null)
            {
                foreach (string path in state.show)
                {
                    GameObject go;
                    if (string.IsNullOrEmpty(path) || !gos.TryGetValue(path, out go) || go == null)
                    {
                        problem = "show path '" + path + "' no existe en la instancia del prefab";
                        return false;
                    }
                    Touch(go, touchedGos);
                    go.SetActive(true);
                }
            }
            if (state.hide != null)
            {
                foreach (string path in state.hide)
                {
                    GameObject go;
                    if (string.IsNullOrEmpty(path) || !gos.TryGetValue(path, out go) || go == null)
                    {
                        problem = "hide path '" + path + "' no existe en la instancia del prefab";
                        return false;
                    }
                    Touch(go, touchedGos);
                    go.SetActive(false);
                }
            }
            if (state.place != null)
            {
                foreach (UiScreenCapturePrefabPlace place in state.place)
                {
                    if (place == null || place.anchoredPosition == null || place.anchoredPosition.Length != 2)
                    {
                        problem = "place invalido: falta anchoredPosition de 2 numeros";
                        return false;
                    }
                    RectTransform rect;
                    if (string.IsNullOrEmpty(place.go) || !rects.TryGetValue(place.go, out rect)
                        || rect == null)
                    {
                        problem = "place.go path '" + place.go
                            + "' no es un RectTransform de la instancia del prefab";
                        return false;
                    }
                    if (!touchedRects.ContainsKey(rect))
                    {
                        touchedRects[rect] = rect.anchoredPosition;
                    }
                    rect.anchoredPosition = new Vector2(place.anchoredPosition[0], place.anchoredPosition[1]);
                }
            }
            return true;
        }

        /// <summary>finally del modo prefab: reabre la escena de origen o deja una escena vacia.</summary>
        static void RestoreOrigin(string origin)
        {
            try
            {
                if (!string.IsNullOrEmpty(origin))
                {
                    EditorSceneManager.OpenScene(origin, OpenSceneMode.Single);
                }
                else
                {
                    EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
                }
            }
            catch (Exception error)
            {
                Log("no se pudo restaurar la escena de origen: " + error.Message);
            }
        }

        // --------------------------------------------------------------- contrato

        static UiScreenContractSlice ReadContract(string path, string label)
        {
            if (!File.Exists(path))
            {
                throw new InvalidOperationException("falta " + label);
            }
            string json = ExtractJsonBlock(File.ReadAllText(path, Encoding.UTF8), label);
            UiScreenContractSlice contract;
            try
            {
                contract = JsonUtility.FromJson<UiScreenContractSlice>(json);
            }
            catch (Exception error)
            {
                throw new InvalidOperationException(label + ": bloque json ilegible (" + error.Message + ")");
            }
            if (contract == null)
            {
                throw new InvalidOperationException(label + ": bloque json vacio");
            }
            if (contract.capture == null)
            {
                throw new InvalidOperationException(label + ": falta capture");
            }
            return contract;
        }

        /// <summary>Un unico bloque cercado ```json en el contrato (misma regla que el parser Python).</summary>
        static string ExtractJsonBlock(string text, string label)
        {
            string[] lines = text.Replace("\r\n", "\n").Replace('\r', '\n').Split('\n');
            int blocks = 0;
            int start = -1;
            int end = -1;
            for (int i = 0; i < lines.Length; i++)
            {
                string trimmed = lines[i].Trim();
                if (string.Equals(trimmed, "```json", StringComparison.Ordinal))
                {
                    blocks++;
                    if (start < 0)
                    {
                        start = i + 1;
                    }
                }
                else if (start >= 0 && end < 0 && trimmed.StartsWith("```", StringComparison.Ordinal))
                {
                    end = i;
                }
            }
            if (blocks != 1 || start < 0 || end < 0 || end <= start)
            {
                throw new InvalidOperationException(label + " tiene " + blocks
                    + " bloques ```json (se espera exactamente 1 cerrado)");
            }
            return string.Join("\n", lines, start, end - start);
        }

        static bool ValidateContract(UiScreenContractSlice contract, string root, out string problem)
        {
            problem = null;
            if (string.IsNullOrEmpty(contract.scene))
            {
                problem = "scene vacio";
                return false;
            }
            UiScreenCaptureSpec capture = contract.capture;
            if (string.IsNullOrEmpty(capture.fresh_dir) || string.IsNullOrEmpty(capture.baseline_dir))
            {
                problem = "capture.fresh_dir y capture.baseline_dir son obligatorios";
                return false;
            }
            if (capture.sizes == null || capture.sizes.Length == 0)
            {
                problem = "capture.sizes vacio";
                return false;
            }
            if (capture.states == null || capture.states.Length == 0)
            {
                problem = "capture.states vacio";
                return false;
            }
            for (int i = 0; i < capture.states.Length; i++)
            {
                UiScreenCaptureState state = capture.states[i];
                if (state == null || string.IsNullOrEmpty(state.id))
                {
                    problem = "capture.states[" + i + "].id vacio";
                    return false;
                }
                for (int c = 0; c < state.id.Length; c++)
                {
                    char ch = state.id[c];
                    bool ok = (ch >= 'a' && ch <= 'z') || (ch >= '0' && ch <= '9') || ch == '_' || ch == '-';
                    if (!ok)
                    {
                        problem = "capture.states[" + i + "].id tiene caracteres fuera de [a-z0-9_-]: "
                            + state.id;
                        return false;
                    }
                }
                if ((state.show == null || state.show.Length == 0) && (state.hide == null || state.hide.Length == 0))
                {
                    problem = "capture.states[" + i + "] no declara show ni hide";
                    return false;
                }
                string sizeProblem = ValidateStateSizes(state.sizes, "capture.states[" + i + "].sizes");
                if (sizeProblem != null)
                {
                    problem = sizeProblem;
                    return false;
                }
                if (HasDeclaredLayout(state.layout))
                {
                    string layoutProblem = ValidateLayoutSchema(state.layout,
                        "capture.states[" + i + "].layout", root);
                    if (layoutProblem != null)
                    {
                        problem = layoutProblem;
                        return false;
                    }
                }
                if (state.place != null)
                {
                    var seenRects = new HashSet<int>();
                    for (int p = 0; p < state.place.Length; p++)
                    {
                        UiScreenCapturePlace place = state.place[p];
                        string where = "capture.states[" + i + "].place[" + p + "]";
                        if (place == null)
                        {
                            problem = where + " es null";
                            return false;
                        }
                        if (place.go == 0)
                        {
                            problem = where + ".go debe ser un fileID distinto de 0";
                            return false;
                        }
                        if (place.rect_file_id == 0)
                        {
                            problem = where + ".rect_file_id debe ser un fileID distinto de 0";
                            return false;
                        }
                        if (!seenRects.Add(place.rect_file_id))
                        {
                            problem = where + ".rect_file_id duplicado: " + place.rect_file_id;
                            return false;
                        }
                        if (place.anchoredPosition == null || place.anchoredPosition.Length != 2)
                        {
                            problem = where + ".anchoredPosition debe ser [x, y] (2 numeros)";
                            return false;
                        }
                        for (int c = 0; c < place.anchoredPosition.Length; c++)
                        {
                            float value = place.anchoredPosition[c];
                            if (float.IsNaN(value) || float.IsInfinity(value))
                            {
                                problem = where + ".anchoredPosition[" + c + "] no es finito";
                                return false;
                            }
                        }
                    }
                }
            }
            return true;
        }

        static bool ParseSizes(string[] texts, out List<Size> sizes, out string problem)
        {
            sizes = new List<Size>();
            problem = null;
            foreach (string raw in texts)
            {
                Size size;
                if (!TryParseSize(raw, out size))
                {
                    problem = "'" + raw + "' no es WxH";
                    return false;
                }
                if (size.W <= 0 || size.H <= 0)
                {
                    problem = "'" + raw + "' tiene dimension <= 0";
                    return false;
                }
                sizes.Add(size);
            }
            if (sizes.Count == 0)
            {
                problem = "sin tamanos";
                return false;
            }
            return true;
        }

        static bool TryParseSize(string text, out Size size)
        {
            size = null;
            string value = (text ?? string.Empty).Trim();
            string[] parts = value.Split('x');
            if (parts.Length != 2)
            {
                return false;
            }
            int width;
            int height;
            if (!int.TryParse(parts[0], NumberStyles.Integer, CultureInfo.InvariantCulture, out width)
                || !int.TryParse(parts[1], NumberStyles.Integer, CultureInfo.InvariantCulture, out height))
            {
                return false;
            }
            if (width <= 0 || height <= 0)
            {
                return false;
            }
            size = new Size { W = width, H = height };
            return true;
        }

        static bool ResolveOutputDir(string root, string relative, out string absolute, out string problem)
        {
            absolute = null;
            problem = null;
            if (string.IsNullOrEmpty(relative) || System.IO.Path.IsPathRooted(relative))
            {
                problem = "directorio de salida invalido: '" + relative + "'";
                return false;
            }
            string full = System.IO.Path.GetFullPath(System.IO.Path.Combine(root, relative));
            string rootFull = System.IO.Path.GetFullPath(root);
            if (!full.StartsWith(rootFull + System.IO.Path.DirectorySeparatorChar, StringComparison.OrdinalIgnoreCase))
            {
                problem = "la salida sale de la raiz del proyecto: " + relative;
                return false;
            }
            absolute = full;
            return true;
        }

        // ---------------------------------------------------------------- escena

        static string ProjectRoot()
        {
            return System.IO.Path.GetFullPath(System.IO.Path.Combine(Application.dataPath, ".."));
        }

        static int DirtySceneCode()
        {
            for (int i = 0; i < SceneManager.sceneCount; i++)
            {
                Scene scene = SceneManager.GetSceneAt(i);
                if (scene.isLoaded && scene.isDirty)
                {
                    Log("hay cambios sin guardar en " + scene.path
                        + ": abrir otra escena los tiraria. Guardar o descartar y reintentar.");
                    return 3;
                }
            }
            return 0;
        }

        /// <summary>
        /// v1.2: indexa TODOS los GameObjects y RectTransforms de la escena (root o hijos, activos o
        /// no) por fileID del YAML. Solo objetos de escena: las instancias de prefab tienen
        /// targetPrefabId != 0 y se excluyen.
        /// </summary>
        static void SceneIndex(Scene scene, out Dictionary<int, GameObject> gos,
            out Dictionary<int, RectTransform> rects)
        {
            gos = new Dictionary<int, GameObject>();
            rects = new Dictionary<int, RectTransform>();
            GameObject[] roots = scene.GetRootGameObjects();
            for (int i = 0; i < roots.Length; i++)
            {
                Transform[] all = roots[i].GetComponentsInChildren<Transform>(true);
                for (int j = 0; j < all.Length; j++)
                {
                    Transform transform = all[j];
                    if (transform == null)
                    {
                        continue;
                    }
                    GameObject go = transform.gameObject;
                    GlobalObjectId goId = GlobalObjectId.GetGlobalObjectIdSlow(go);
                    if (goId.targetPrefabId == 0 && goId.targetObjectId != 0)
                    {
                        gos[unchecked((int)goId.targetObjectId)] = go;
                    }
                    RectTransform rect = transform as RectTransform;
                    if (rect != null)
                    {
                        GlobalObjectId rectId = GlobalObjectId.GetGlobalObjectIdSlow(rect);
                        if (rectId.targetPrefabId == 0 && rectId.targetObjectId != 0)
                        {
                            rects[unchecked((int)rectId.targetObjectId)] = rect;
                        }
                    }
                }
            }
        }

        static void Touch(GameObject go, Dictionary<GameObject, bool> touchedGos)
        {
            if (!touchedGos.ContainsKey(go))
            {
                touchedGos[go] = go.activeSelf;
            }
        }

        static bool ApplyState(Dictionary<int, GameObject> gos, Dictionary<int, RectTransform> rects,
            UiScreenCaptureState state, Dictionary<GameObject, bool> touchedGos,
            Dictionary<RectTransform, Vector2> touchedRects, out string problem)
        {
            problem = null;
            if (state.show != null)
            {
                foreach (int fileId in state.show)
                {
                    GameObject go;
                    if (!gos.TryGetValue(fileId, out go) || go == null)
                    {
                        problem = "show fileID " + fileId + " no es un GameObject de la escena";
                        return false;
                    }
                    Touch(go, touchedGos);
                    go.SetActive(true);
                }
            }
            if (state.hide != null)
            {
                foreach (int fileId in state.hide)
                {
                    GameObject go;
                    if (!gos.TryGetValue(fileId, out go) || go == null)
                    {
                        problem = "hide fileID " + fileId + " no es un GameObject de la escena";
                        return false;
                    }
                    Touch(go, touchedGos);
                    go.SetActive(false);
                }
            }
            if (state.place != null)
            {
                foreach (UiScreenCapturePlace place in state.place)
                {
                    if (place == null || place.anchoredPosition == null || place.anchoredPosition.Length != 2)
                    {
                        problem = "place invalido: falta anchoredPosition de 2 numeros";
                        return false;
                    }
                    GameObject owner;
                    if (!gos.TryGetValue(place.go, out owner) || owner == null)
                    {
                        problem = "place.go fileID " + place.go + " no es un GameObject de la escena";
                        return false;
                    }
                    RectTransform rect;
                    if (!rects.TryGetValue(place.rect_file_id, out rect) || rect == null)
                    {
                        problem = "place.rect_file_id " + place.rect_file_id
                            + " no es un RectTransform de la escena";
                        return false;
                    }
                    if (rect.gameObject != owner)
                    {
                        problem = "place.rect_file_id " + place.rect_file_id
                            + " no pertenece al GameObject " + place.go;
                        return false;
                    }
                    if (!touchedRects.ContainsKey(rect))
                    {
                        touchedRects[rect] = rect.anchoredPosition;
                    }
                    rect.anchoredPosition = new Vector2(place.anchoredPosition[0], place.anchoredPosition[1]);
                }
            }
            return true;
        }

        /// <summary>
        /// Canvas y camara del estado: por cada GO mostrado busca un Canvas con worldCamera en el
        /// propio GO, en su padre o en sus hijos (v1.2: el primer mostrado puede ser un hijo sin
        /// Canvas, p. ej. un panel dentro de Canvas_UI).
        /// </summary>
        static bool ResolveCanvasAndCamera(Dictionary<int, GameObject> gos,
            UiScreenCaptureState state, out Canvas canvas, out Camera camera, out string problem)
        {
            canvas = null;
            camera = null;
            problem = null;
            if (state.show != null)
            {
                foreach (int fileId in state.show)
                {
                    GameObject go;
                    if (!gos.TryGetValue(fileId, out go) || go == null)
                    {
                        continue;
                    }
                    Canvas candidate = FindCanvas(go);
                    if (candidate != null && candidate.worldCamera != null)
                    {
                        canvas = candidate;
                        camera = candidate.worldCamera;
                        break;
                    }
                }
            }
            if (canvas == null || camera == null)
            {
                problem = "ningun GO mostrado tiene Canvas ScreenSpaceCamera con worldCamera";
                return false;
            }
            return true;
        }

        static Canvas FindCanvas(GameObject go)
        {
            Canvas own = go.GetComponent<Canvas>();
            if (own != null && own.worldCamera != null)
            {
                return own;
            }
            Canvas parent = go.GetComponentInParent<Canvas>(true);
            if (parent != null && parent.worldCamera != null)
            {
                return parent;
            }
            Canvas[] children = go.GetComponentsInChildren<Canvas>(true);
            for (int i = 0; i < children.Length; i++)
            {
                if (children[i] != null && children[i].worldCamera != null)
                {
                    return children[i];
                }
            }
            return null;
        }

        // ---------------------------------------------------------------- render

        static bool RenderState(Camera camera, Canvas canvas, string state, Size size,
            out byte[] png, out int colours, out string problem)
        {
            png = null;
            colours = 0;
            problem = null;
            RenderTexture previousActive = RenderTexture.active;
            RenderTexture previousTarget = camera.targetTexture;
            RenderTexture buffer = null;
            Texture2D texture = null;
            try
            {
                buffer = RenderTexture.GetTemporary(size.W, size.H, 24, RenderTextureFormat.ARGB32);
                camera.targetTexture = buffer;

                // El layout no corre solo en el editor: con la RT ya enlazada, el canvas mide
                // WxH (escaler 900x1900 match 0) y el rebuild deja los rects en su lugar final.
                var canvasRect = canvas.transform as RectTransform;
                Canvas.ForceUpdateCanvases();
                if (canvasRect != null)
                {
                    LayoutRebuilder.ForceRebuildLayoutImmediate(canvasRect);
                }
                Canvas.ForceUpdateCanvases();

                string fitterProblem;
                if (!EnsureAspectFitters(canvas, state, size, false, out fitterProblem))
                {
                    problem = fitterProblem;
                    return false;
                }

                camera.Render();

                RenderTexture.active = buffer;
                texture = new Texture2D(size.W, size.H, TextureFormat.RGBA32, false);
                texture.ReadPixels(new Rect(0, 0, size.W, size.H), 0, 0);
                texture.Apply();
                colours = CountColours(texture);
                png = texture.EncodeToPNG();
                if (png == null || png.Length == 0)
                {
                    problem = "EncodeToPNG devolvio 0 bytes";
                    return false;
                }
                return true;
            }
            catch (Exception error)
            {
                problem = error.GetType().Name + ": " + error.Message;
                return false;
            }
            finally
            {
                RenderTexture.active = previousActive;
                camera.targetTexture = previousTarget;
                if (texture != null)
                {
                    UnityEngine.Object.DestroyImmediate(texture);
                }
                if (buffer != null)
                {
                    RenderTexture.ReleaseTemporary(buffer);
                }
            }
        }

        /// <summary>
        /// AspectRatioFitter es [ExecuteAlways] y escribe el rect del root que gobierna: si tras el
        /// rebuild el aspecto del rect no coincide con su m_AspectRatio, se re-habilita en memoria
        /// para forzar UpdateRect. Si sigue mal, se falla: nunca se captura un layout equivocado.
        /// </summary>
        static bool EnsureAspectFitters(Canvas canvas, string state, Size size, bool retried,
            out string problem)
        {
            problem = null;
            AspectRatioFitter[] fitters = canvas.GetComponentsInChildren<AspectRatioFitter>(false);
            for (int i = 0; i < fitters.Length; i++)
            {
                AspectRatioFitter fitter = fitters[i];
                if (fitter == null || !fitter.enabled || fitter.aspectRatio <= 0f)
                {
                    continue;
                }
                var rect = fitter.transform as RectTransform;
                if (rect == null)
                {
                    continue;
                }
                if (AspectOk(rect, fitter))
                {
                    continue;
                }
                if (!retried)
                {
                    fitter.enabled = false;
                    fitter.enabled = true;
                    Canvas.ForceUpdateCanvases();
                    var canvasRect = canvas.transform as RectTransform;
                    if (canvasRect != null)
                    {
                        LayoutRebuilder.ForceRebuildLayoutImmediate(canvasRect);
                    }
                    return EnsureAspectFitters(canvas, state, size, true, out problem);
                }
                float actual = rect.rect.height > 0f ? rect.rect.width / rect.rect.height : 0f;
                problem = "FITTER-NOT-UPDATED " + state + " " + size.Label + " · " + fitter.gameObject.name
                    + " rect " + rect.rect.width.ToString("F2", CultureInfo.InvariantCulture) + "x"
                    + rect.rect.height.ToString("F2", CultureInfo.InvariantCulture) + " aspecto "
                    + actual.ToString("F4", CultureInfo.InvariantCulture) + " esperado "
                    + fitter.aspectRatio.ToString("F4", CultureInfo.InvariantCulture);
                return false;
            }
            return true;
        }

        static bool AspectOk(RectTransform rect, AspectRatioFitter fitter)
        {
            if (rect.rect.height <= 0f)
            {
                return false;
            }
            double actual = (double)rect.rect.width / (double)rect.rect.height;
            return Math.Abs(actual - (double)fitter.aspectRatio) <= AspectTolerance;
        }

        static int CountColours(Texture2D texture)
        {
            Color32[] pixels = texture.GetPixels32();
            var seen = new HashSet<Color32>();
            for (int i = 0; i < pixels.Length; i++)
            {
                seen.Add(pixels[i]);
            }
            return seen.Count;
        }

        // ------------------------------------------------------------- layout v1.5

        sealed class LayoutTouch
        {
            public CanvasScaler[] Scalers;
            public Vector2[] ScalerResolutions;
            public LetterBoxer[] Letterboxes;
            public Vector2[] LetterboxRatios;
            public readonly List<RectTransform> Rects = new List<RectTransform>();
            public readonly List<RectSnapshot> RectSnapshots = new List<RectSnapshot>();
            public readonly List<Image> Images = new List<Image>();
            public readonly List<Sprite> Sprites = new List<Sprite>();
        }

        struct RectSnapshot
        {
            public Vector2 AnchorMin;
            public Vector2 AnchorMax;
            public Vector2 AnchoredPosition;
            public Vector2 SizeDelta;
            public Quaternion LocalRotation;
        }

        /// <summary>Tamanos del estado: override CLI, sizes propios del estado o capture.sizes.</summary>
        static bool ResolveStateSizes(string[] stateSizesRaw, string sizesOverride,
            string[] contractSizes, out List<Size> stateSizes, out string problem)
        {
            stateSizes = null;
            problem = null;
            string[] texts;
            if (sizesOverride != null)
            {
                texts = sizesOverride.Split(new[] { ',' }, StringSplitOptions.RemoveEmptyEntries);
            }
            else if (stateSizesRaw != null && stateSizesRaw.Length > 0)
            {
                texts = stateSizesRaw;
            }
            else
            {
                texts = contractSizes;
            }
            return ParseSizes(texts, out stateSizes, out problem);
        }

        static string ValidateStateSizes(string[] sizes, string where)
        {
            if (sizes == null)
            {
                return null;
            }
            if (sizes.Length == 0)
            {
                return where + " vacio";
            }
            var seen = new HashSet<string>();
            for (int i = 0; i < sizes.Length; i++)
            {
                Size parsed;
                if (!TryParseSize(sizes[i], out parsed))
                {
                    return where + "[" + i + "] no es WxH";
                }
                if (!seen.Add(sizes[i].Trim()))
                {
                    return where + "[" + i + "] duplicado: " + sizes[i];
                }
            }
            return null;
        }

        static string ValidatePair(float[] pair, string where)
        {
            if (pair == null)
            {
                return null;
            }
            if (pair.Length != 2)
            {
                return where + " debe ser [x, y] (2 numeros)";
            }
            for (int c = 0; c < 2; c++)
            {
                if (float.IsNaN(pair[c]) || float.IsInfinity(pair[c]))
                {
                    return where + "[" + c + "] no es finito";
                }
            }
            return null;
        }

        /// <summary>
        /// v1.5: un `state.layout` declarado se detecta por sus miembros, no por != null:
        /// JsonUtility materializa un objeto no-null para un campo [Serializable] ausente
        /// (layoutNull=False aun sin clave `layout` en el contrato). Un objeto sin ningun
        /// miembro (layout ausente o `{}`) no cuenta como layout; el schema estricto de
        /// claves desconocidas / `{}` / pertenencia de fileIDs vive en Python (screen_contract.py).
        /// </summary>
        static bool HasDeclaredLayout(UiScreenCaptureLayout layout)
        {
            return layout != null
                && (layout.scaler != null || layout.letterbox != null
                    || layout.rects != null || layout.sprites != null);
        }

        /// <summary>v1.5: espeja el schema de `state.layout` (claves desconocidas: ver Python).</summary>
        static string ValidateLayoutSchema(UiScreenCaptureLayout layout, string where, string root)
        {
            if (layout.scaler != null)
            {
                if (layout.scaler.Length != 2)
                {
                    return where + ".scaler debe ser [width, height] (2 numeros)";
                }
                for (int c = 0; c < 2; c++)
                {
                    float value = layout.scaler[c];
                    if (float.IsNaN(value) || float.IsInfinity(value) || value <= 0f)
                    {
                        return where + ".scaler[" + c + "] debe ser > 0 y finito";
                    }
                }
            }
            if (layout.letterbox != null)
            {
                if (layout.letterbox.Length != 2)
                {
                    return where + ".letterbox debe ser [w, h] (2 numeros)";
                }
                for (int c = 0; c < 2; c++)
                {
                    float value = layout.letterbox[c];
                    if (float.IsNaN(value) || float.IsInfinity(value) || value <= 0f)
                    {
                        return where + ".letterbox[" + c + "] debe ser > 0 y finito";
                    }
                }
            }
            if (layout.rects != null)
            {
                if (layout.rects.Length == 0)
                {
                    return where + ".rects vacio";
                }
                var seenRects = new HashSet<int>();
                for (int r = 0; r < layout.rects.Length; r++)
                {
                    UiScreenCaptureLayoutRect item = layout.rects[r];
                    string rwhere = where + ".rects[" + r + "]";
                    if (item == null)
                    {
                        return rwhere + " es null";
                    }
                    if (item.go == 0)
                    {
                        return rwhere + ".go debe ser un fileID distinto de 0";
                    }
                    if (item.rect_file_id == 0)
                    {
                        return rwhere + ".rect_file_id debe ser un fileID distinto de 0";
                    }
                    if (!seenRects.Add(item.rect_file_id))
                    {
                        return rwhere + ".rect_file_id duplicado: " + item.rect_file_id;
                    }
                    string pairProblem = ValidatePair(item.anchorMin, rwhere + ".anchorMin");
                    if (pairProblem == null)
                    {
                        pairProblem = ValidatePair(item.anchorMax, rwhere + ".anchorMax");
                    }
                    if (pairProblem == null)
                    {
                        pairProblem = ValidatePair(item.anchoredPosition, rwhere + ".anchoredPosition");
                    }
                    if (pairProblem == null)
                    {
                        pairProblem = ValidatePair(item.sizeDelta, rwhere + ".sizeDelta");
                    }
                    if (pairProblem != null)
                    {
                        return pairProblem;
                    }
                    if (!float.IsNaN(item.rotZ) && float.IsInfinity(item.rotZ))
                    {
                        return rwhere + ".rotZ no es finito";
                    }
                }
            }
            if (layout.sprites != null)
            {
                if (layout.sprites.Length == 0)
                {
                    return where + ".sprites vacio";
                }
                var seenFiles = new HashSet<int>();
                for (int s = 0; s < layout.sprites.Length; s++)
                {
                    UiScreenCaptureLayoutSprite item = layout.sprites[s];
                    string swhere = where + ".sprites[" + s + "]";
                    if (item == null)
                    {
                        return swhere + " es null";
                    }
                    if (item.go == 0)
                    {
                        return swhere + ".go debe ser un fileID distinto de 0";
                    }
                    if (item.file_id == 0)
                    {
                        return swhere + ".file_id debe ser un fileID distinto de 0";
                    }
                    if (!seenFiles.Add(item.file_id))
                    {
                        return swhere + ".file_id duplicado: " + item.file_id;
                    }
                    if (string.IsNullOrEmpty(item.sprite_path))
                    {
                        return swhere + ".sprite_path debe ser un path no vacio";
                    }
                    if (!File.Exists(System.IO.Path.Combine(root, item.sprite_path)))
                    {
                        return swhere + ".sprite_path no existe: " + item.sprite_path;
                    }
                }
            }
            return null;
        }

        /// <summary>v1.5: indexa todos los Image de la escena por fileID (mismo criterio que SceneIndex).</summary>
        static Dictionary<int, Image> ImageIndex(Scene scene)
        {
            var images = new Dictionary<int, Image>();
            GameObject[] roots = scene.GetRootGameObjects();
            for (int i = 0; i < roots.Length; i++)
            {
                Image[] found = roots[i].GetComponentsInChildren<Image>(true);
                for (int j = 0; j < found.Length; j++)
                {
                    Image image = found[j];
                    if (image == null)
                    {
                        continue;
                    }
                    GlobalObjectId id = GlobalObjectId.GetGlobalObjectIdSlow(image);
                    if (id.targetPrefabId == 0 && id.targetObjectId != 0)
                    {
                        images[unchecked((int)id.targetObjectId)] = image;
                    }
                }
            }
            return images;
        }

        /// <summary>
        /// Aplica `state.layout` en memoria y anota lo tocado en <paramref name="touch"/>: scalers
        /// de todos los Canvas (referenceResolution), todos los LetterBoxer (x/y), rects del estado
        /// (anchorMin/anchorMax/anchoredPosition/sizeDelta/rotZ) e Image.sprite por path.
        /// </summary>
        static bool ApplyLayout(Scene scene, Dictionary<int, GameObject> gos,
            Dictionary<int, RectTransform> rects, Dictionary<int, Image> images,
            UiScreenCaptureLayout layout, string stateId, LayoutTouch touch, out string problem)
        {
            problem = null;
            GameObject[] roots = scene.GetRootGameObjects();
            if (layout.scaler != null)
            {
                var scalers = new List<CanvasScaler>();
                for (int i = 0; i < roots.Length; i++)
                {
                    scalers.AddRange(roots[i].GetComponentsInChildren<CanvasScaler>(true));
                }
                touch.Scalers = scalers.ToArray();
                touch.ScalerResolutions = new Vector2[scalers.Count];
                for (int i = 0; i < scalers.Count; i++)
                {
                    touch.ScalerResolutions[i] = scalers[i].referenceResolution;
                    scalers[i].referenceResolution = new Vector2(layout.scaler[0], layout.scaler[1]);
                }
            }
            if (layout.letterbox != null)
            {
                var boxes = new List<LetterBoxer>();
                for (int i = 0; i < roots.Length; i++)
                {
                    boxes.AddRange(roots[i].GetComponentsInChildren<LetterBoxer>(true));
                }
                touch.Letterboxes = boxes.ToArray();
                touch.LetterboxRatios = new Vector2[boxes.Count];
                for (int i = 0; i < boxes.Count; i++)
                {
                    touch.LetterboxRatios[i] = new Vector2(boxes[i].x, boxes[i].y);
                    boxes[i].x = layout.letterbox[0];
                    boxes[i].y = layout.letterbox[1];
                }
            }
            if (layout.rects != null)
            {
                foreach (UiScreenCaptureLayoutRect item in layout.rects)
                {
                    GameObject owner;
                    if (!gos.TryGetValue(item.go, out owner) || owner == null)
                    {
                        problem = "layout.rects go fileID " + item.go
                            + " no es un GameObject de la escena";
                        return false;
                    }
                    RectTransform rect;
                    if (!rects.TryGetValue(item.rect_file_id, out rect) || rect == null)
                    {
                        problem = "layout.rects rect_file_id " + item.rect_file_id
                            + " no es un RectTransform de la escena";
                        return false;
                    }
                    if (rect.gameObject != owner)
                    {
                        problem = "layout.rects rect_file_id " + item.rect_file_id
                            + " no pertenece al GameObject " + item.go;
                        return false;
                    }
                    var snapshot = new RectSnapshot
                    {
                        AnchorMin = rect.anchorMin,
                        AnchorMax = rect.anchorMax,
                        AnchoredPosition = rect.anchoredPosition,
                        SizeDelta = rect.sizeDelta,
                        LocalRotation = rect.localRotation,
                    };
                    touch.Rects.Add(rect);
                    touch.RectSnapshots.Add(snapshot);
                    if (item.anchorMin != null)
                    {
                        rect.anchorMin = new Vector2(item.anchorMin[0], item.anchorMin[1]);
                    }
                    if (item.anchorMax != null)
                    {
                        rect.anchorMax = new Vector2(item.anchorMax[0], item.anchorMax[1]);
                    }
                    if (item.anchoredPosition != null)
                    {
                        rect.anchoredPosition = new Vector2(item.anchoredPosition[0], item.anchoredPosition[1]);
                    }
                    if (item.sizeDelta != null)
                    {
                        rect.sizeDelta = new Vector2(item.sizeDelta[0], item.sizeDelta[1]);
                    }
                    if (!float.IsNaN(item.rotZ))
                    {
                        rect.localRotation = Quaternion.Euler(0f, 0f, item.rotZ);
                    }
                }
            }
            if (layout.sprites != null)
            {
                foreach (UiScreenCaptureLayoutSprite item in layout.sprites)
                {
                    GameObject owner;
                    if (!gos.TryGetValue(item.go, out owner) || owner == null)
                    {
                        problem = "layout.sprites go fileID " + item.go
                            + " no es un GameObject de la escena";
                        return false;
                    }
                    Image image;
                    if (!images.TryGetValue(item.file_id, out image) || image == null)
                    {
                        problem = "layout.sprites file_id " + item.file_id
                            + " no es un Image de la escena";
                        return false;
                    }
                    if (image.gameObject != owner)
                    {
                        problem = "layout.sprites file_id " + item.file_id
                            + " no pertenece al GameObject " + item.go;
                        return false;
                    }
                    Sprite sprite = AssetDatabase.LoadAssetAtPath<Sprite>(item.sprite_path);
                    if (sprite == null)
                    {
                        problem = "layout.sprites sprite_path no carga como Sprite: " + item.sprite_path;
                        return false;
                    }
                    touch.Images.Add(image);
                    touch.Sprites.Add(image.sprite);
                    image.sprite = sprite;
                }
            }
            return true;
        }

        /// <summary>v1.5: deshace lo anotado en <paramref name="touch"/> (fin del estado).</summary>
        static void RestoreLayout(LayoutTouch touch)
        {
            if (touch == null)
            {
                return;
            }
            for (int i = 0; i < touch.Images.Count; i++)
            {
                Image image = touch.Images[i];
                if (image != null)
                {
                    image.sprite = touch.Sprites[i];
                }
            }
            for (int i = touch.Rects.Count - 1; i >= 0; i--)
            {
                RectTransform rect = touch.Rects[i];
                if (rect == null)
                {
                    continue;
                }
                RectSnapshot snapshot = touch.RectSnapshots[i];
                rect.anchorMin = snapshot.AnchorMin;
                rect.anchorMax = snapshot.AnchorMax;
                rect.anchoredPosition = snapshot.AnchoredPosition;
                rect.sizeDelta = snapshot.SizeDelta;
                rect.localRotation = snapshot.LocalRotation;
            }
            if (touch.Letterboxes != null)
            {
                for (int i = 0; i < touch.Letterboxes.Length; i++)
                {
                    LetterBoxer box = touch.Letterboxes[i];
                    if (box == null)
                    {
                        continue;
                    }
                    box.x = touch.LetterboxRatios[i].x;
                    box.y = touch.LetterboxRatios[i].y;
                }
            }
            if (touch.Scalers != null)
            {
                for (int i = 0; i < touch.Scalers.Length; i++)
                {
                    CanvasScaler scaler = touch.Scalers[i];
                    if (scaler != null)
                    {
                        scaler.referenceResolution = touch.ScalerResolutions[i];
                    }
                }
            }
        }

        // -------------------------------------------------------------- restaurar

        static void SnapshotFitters(Scene scene, List<KeyValuePair<AspectRatioFitter, bool>> fitters)
        {
            GameObject[] all = scene.GetRootGameObjects();
            for (int i = 0; i < all.Length; i++)
            {
                AspectRatioFitter[] found = all[i].GetComponentsInChildren<AspectRatioFitter>(true);
                for (int j = 0; j < found.Length; j++)
                {
                    fitters.Add(new KeyValuePair<AspectRatioFitter, bool>(found[j], found[j].enabled));
                }
            }
        }

        /// <summary>
        /// v1.2: restaura solo lo tocado (activeSelf de cada GO, anchoredPosition de cada RT,
        /// orden inverso) y enabled de cada AspectRatioFitter; luego Reload reabre la escena.
        /// </summary>
        static void Restore(Dictionary<GameObject, bool> touchedGos,
            Dictionary<RectTransform, Vector2> touchedRects,
            List<KeyValuePair<AspectRatioFitter, bool>> fitters)
        {
            if (touchedGos != null)
            {
                var ordered = new List<KeyValuePair<GameObject, bool>>(touchedGos);
                for (int i = ordered.Count - 1; i >= 0; i--)
                {
                    GameObject go = ordered[i].Key;
                    if (go != null && go.activeSelf != ordered[i].Value)
                    {
                        go.SetActive(ordered[i].Value);
                    }
                }
            }
            if (touchedRects != null)
            {
                var orderedRects = new List<KeyValuePair<RectTransform, Vector2>>(touchedRects);
                for (int i = orderedRects.Count - 1; i >= 0; i--)
                {
                    RectTransform rect = orderedRects[i].Key;
                    if (rect != null)
                    {
                        rect.anchoredPosition = orderedRects[i].Value;
                    }
                }
            }
            for (int i = fitters.Count - 1; i >= 0; i--)
            {
                AspectRatioFitter fitter = fitters[i].Key;
                if (fitter != null && fitter.enabled != fitters[i].Value)
                {
                    fitter.enabled = fitters[i].Value;
                }
            }
        }

        /// <summary>Reabre la escena de origen desde disco: descarta el estado forzado sin guardar.</summary>
        static void Reload(string scenePath)
        {
            if (string.IsNullOrEmpty(scenePath))
            {
                return;
            }
            try
            {
                EditorSceneManager.OpenScene(scenePath, OpenSceneMode.Single);
            }
            catch (Exception error)
            {
                Log("no se pudo volver a " + scenePath + ": " + error.Message);
            }
        }

        static void Log(string message)
        {
            Debug.Log("[UiScreenCapture] " + message);
        }
    }
}
#endif
