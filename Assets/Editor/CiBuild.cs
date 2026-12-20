using System;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.Build.Reporting;
using UnityEngine;

/// <summary>
/// Builds de CI/prueba por linea de comandos.
///
///   Unity.exe -batchmode -quit -projectPath &lt;repo&gt; -buildTarget webgl ^
///             -executeMethod CiBuild.BuildWebGL -logFile Builds/webgl.log
///
/// Los builds salen a Builds/&lt;target&gt;/ y el script imprime "BUILD RESULT: ..."
/// para poder parsearlo desde afuera.
/// </summary>
public static class CiBuild
{
    const string OutRoot = "Builds";

    static string[] Scenes()
    {
        var fromSettings = EditorBuildSettings.scenes
            .Where(s => s.enabled)
            .Select(s => s.path)
            .ToArray();
        if (fromSettings.Length > 0) return fromSettings;

        return AssetDatabase.FindAssets("t:Scene", new[] { "Assets" })
            .Select(AssetDatabase.GUIDToAssetPath)
            .Where(p => p.EndsWith(".unity", StringComparison.OrdinalIgnoreCase))
            .OrderBy(p => p)
            .ToArray();
    }

    static void Report(BuildReport report, string label)
    {
        var s = report.summary;
        Debug.Log($"BUILD RESULT: {label} {s.result} errors={s.totalErrors} warnings={s.totalWarnings} " +
                  $"size={(s.totalSize / (1024f * 1024f)):F1}MB time={s.totalTime} out={s.outputPath}");
        if (s.result != BuildResult.Succeeded)
            throw new Exception($"Build {label} failed: {s.result}");
    }

    [MenuItem("CI/Build WebGL")]
    public static void BuildWebGL()
    {
        System.IO.Directory.CreateDirectory(System.IO.Path.Combine(OutRoot, "WebGL"));
        var scenes = Scenes();
        Debug.Log($"CI scenes ({scenes.Length}): {string.Join(", ", scenes)}");

        // Para servir el build con un http.server simple, sin headers de compresion.
        var prev = PlayerSettings.WebGL.compressionFormat;
        try
        {
            PlayerSettings.WebGL.compressionFormat = WebGLCompressionFormat.Disabled;
            var report = BuildPipeline.BuildPlayer(new BuildPlayerOptions
            {
                scenes = scenes,
                locationPathName = System.IO.Path.Combine(OutRoot, "WebGL"),
                target = BuildTarget.WebGL,
                options = BuildOptions.None,
            });
            Report(report, "webgl");
        }
        finally
        {
            PlayerSettings.WebGL.compressionFormat = prev;
        }
    }

    [MenuItem("CI/Build WebGL (Game scene only)")]
    public static void BuildWebGLGameOnly()
    {
        System.IO.Directory.CreateDirectory(System.IO.Path.Combine(OutRoot, "WebGL-Game"));

        // Build de prueba: arranca directo en Game.unity, sin pasar por el login.
        var scenes = new[] { "Assets/Scenes/Game.unity" };
        Debug.Log($"CI scenes ({scenes.Length}): {string.Join(", ", scenes)}");

        var prev = PlayerSettings.WebGL.compressionFormat;
        try
        {
            PlayerSettings.WebGL.compressionFormat = WebGLCompressionFormat.Disabled;
            var report = BuildPipeline.BuildPlayer(new BuildPlayerOptions
            {
                scenes = scenes,
                locationPathName = System.IO.Path.Combine(OutRoot, "WebGL-Game"),
                target = BuildTarget.WebGL,
                options = BuildOptions.None,
            });
            Report(report, "webgl-game");
        }
        finally
        {
            PlayerSettings.WebGL.compressionFormat = prev;
        }
    }

    // El prelude compone los servicios, siembra inventory/config y carga Game por nombre.
    // Van TODAS las escenas: el juego navega a BallPass/MainMenu/Lobby y sin ellas
    // el build queda en negro con "Scene couldn't be loaded".
    static string[] DevPreludeScenes()
    {
        return new[]
        {
            "Assets/Scenes/Dev/DevGame.unity",
            "Assets/Scenes/Game.unity",
            "Assets/Scenes/MainMenu.unity",
            "Assets/Scenes/BallPass.unity",
            "Assets/Scenes/Matching.unity",
            "Assets/Scenes/Lobby.unity",
            "Assets/Scenes/PvPPowerUps.unity",
            "Assets/Scenes/PvPResult.unity",
            "Assets/Scenes/Login.unity",
        };
    }

    [MenuItem("CI/Build WebGL (dev prelude)")]
    public static void BuildWebGLDevPrelude()
    {
        System.IO.Directory.CreateDirectory(System.IO.Path.Combine(OutRoot, "WebGL-Dev"));

        var scenes = DevPreludeScenes();
        Debug.Log($"CI scenes ({scenes.Length}): {string.Join(", ", scenes)}");

        var prev = PlayerSettings.WebGL.compressionFormat;
        try
        {
            PlayerSettings.WebGL.compressionFormat = WebGLCompressionFormat.Disabled;
            var report = BuildPipeline.BuildPlayer(new BuildPlayerOptions
            {
                scenes = scenes,
                locationPathName = System.IO.Path.Combine(OutRoot, "WebGL-Dev"),
                target = BuildTarget.WebGL,
                options = BuildOptions.None,
            });
            Report(report, "webgl-dev");
        }
        finally
        {
            PlayerSettings.WebGL.compressionFormat = prev;
        }
    }

    [MenuItem("CI/Build Android")]
    public static void BuildAndroid()
    {
        System.IO.Directory.CreateDirectory(System.IO.Path.Combine(OutRoot, "Android"));
        var scenes = Scenes();
        Debug.Log($"CI scenes ({scenes.Length}): {string.Join(", ", scenes)}");

        EditorUserBuildSettings.buildAppBundle = false;
        PlayerSettings.Android.useCustomKeystore = false;

        var report = BuildPipeline.BuildPlayer(new BuildPlayerOptions
        {
            scenes = scenes,
            locationPathName = System.IO.Path.Combine(OutRoot, "Android", "MatchBall-dev.apk"),
            target = BuildTarget.Android,
            options = BuildOptions.Development,
        });
        Report(report, "android");
    }

    /// <summary>
    /// Demo jugable sin backend: arranca en DevGame.unity, que compone los servicios y entra a Game por
    /// nombre, evitando el Login (el backend https://back.matchballance.com ya no resuelve).
    /// </summary>
    [MenuItem("CI/Build Android (dev prelude)")]
    public static void BuildAndroidDevPrelude()
    {
        System.IO.Directory.CreateDirectory(System.IO.Path.Combine(OutRoot, "Android"));

        var scenes = DevPreludeScenes();
        Debug.Log($"CI scenes ({scenes.Length}): {string.Join(", ", scenes)}");

        EditorUserBuildSettings.buildAppBundle = false;
        PlayerSettings.Android.useCustomKeystore = false;

        var report = BuildPipeline.BuildPlayer(new BuildPlayerOptions
        {
            scenes = scenes,
            locationPathName = System.IO.Path.Combine(OutRoot, "Android", "MatchBallance-demo.apk"),
            target = BuildTarget.Android,
            options = BuildOptions.None,
        });
        Report(report, "android-devprelude");
    }
}
