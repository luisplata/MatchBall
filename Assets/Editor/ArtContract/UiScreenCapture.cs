// UiScreenCapture: gate de captura de estados para pantallas del Screen Kit v1 (v1.2).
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

    [Serializable]
    public sealed class UiScreenCaptureState
    {
        public string id;
        public int[] show;
        public int[] hide;
        public UiScreenCapturePlace[] place;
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
            if (!ValidateContract(contract, out sceneProblem))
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

                Log("captura " + screen + ": escena " + scenePath + " · " + contract.capture.states.Length
                    + " estado(s) x " + sizes.Count + " tamano(s) · salida " + outRel
                    + (baseline ? " (baseline)" : " (fresca)"));

                foreach (UiScreenCaptureState state in contract.capture.states)
                {
                    string stateProblem;
                    if (!ApplyState(gos, rects, state, touchedGos, touchedRects, out stateProblem))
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

                    foreach (Size size in sizes)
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

        static bool ValidateContract(UiScreenContractSlice contract, out string problem)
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
