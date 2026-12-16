# Contrato de pantalla: Splash (Screen Kit v1)

Pantalla **Splash** (piloto de produccion del pipeline de UI). El contrato es este documento:
prosa para humanos + un unico bloque cercado json (abajo) que `build_screen.py` consume y que
`check_screen.py` (P1b) valida. El formato y las reglas viven en `Docs/art/pipeline-ui-screens-v1.md`.

## Que cubre

- Escena: `Assets/Scenes/Login.unity`, dos canvases apilados (opening `438133300` orden 1 y login
  `1874291165` orden 0), escaler 900x1900 match 0, ScreenSpaceCamera.
- Piezas nuevas bajo `Assets/Art/UI/Splash/` (nunca assets legacy, nunca GUIDs legacy):
  `ui_splash_bg_01.png` (1080x1920, fondo full-bleed, opaco, Layer), `ui_splash_title_01.png`
  (840x600, placa oscura + borde teal + blob naranja en el slot de wordmark, cutout, SVG) y
  `ui_splash_btn_login_01.png` (300x110, pill naranja glossy sin texto, cutout, SVG).
- Los nodos declarados (GO + componente por fileID, rect, fitter, boton, label) se cablean en la
  escena en su propio change (P2, `Login.unity`). Este contrato y el builder no tocan la escena.

## Referencia y aprobacion (0.2 / 1.5 / 1.7)

- Concepto aprobado de referencia: `Docs/art/evidence/concepts/v12/splash.jpg` (v12).
- Fondo `ui_splash_bg_01`: generado con Layer MCP en el workspace
  `f961d473-cc56-4193-aad7-e2a65c0d24f4` con el reference set entrenado
  `9c9955ea-f521-4fe1-b43e-9f11f699709d` (`matchballance-style-v1`, LoRA sobre flux), 1 corrida de
  4 variantes a 1080x1920, costo real **6.8 CU** (estimado 6.8; cap acordado 24 CU; presupuesto
  estimado 12 CU). Candidatos publicados en `Docs/art/evidence/concepts/v16/` y en la pagina de
  revision `https://luisplata.github.io/MatchBall/`. Se eligio el candidato D
  (`b8761ce1-012c-4820-88d9-23ae791145bc`): blobs magenta/naranja/teal solo en bordes y esquinas,
  centro plum libre, sin personaje, sin placa, sin boton, sin texto.
- Wordmark (0.2): se acepta el blob naranja abstracto como placeholder en el slot `wordmark`
  durante este ciclo; el wordmark legal lo reemplaza despues en el mismo id/path/px. No se inventa
  texto en la imagen: el unico texto de la pantalla es el TMP "Login".
- Piezas SVG `ui_splash_title_01.svg` y `ui_splash_btn_login_01.svg`: fuente vectorial en
  `Docs/art/ui/splash/src/`. El raster aprobado se produjo con Google Chrome 159 headless
  (`--screenshot`, fondo transparente, viewport exacto 1680x1200 y 900x330) a partir del SVG, se
  ingirio en `Docs/art/ui/splash/approved/` y su sha256 quedo en el bloque json. El builder solo
  baja el raster aprobado (LANCZOS exacto 2x/3x) al `px_entrega`: no rasteriza SVG.
- Aprobacion: el maintainer delego la aprobacion en esta corrida (`maintainer (auto-delegated)`,
  fecha 2026-12-15); cada pieza registra `approval.state = approved`, `approved_by`, `date`,
  `review_url`, `approved_piece` y `approved_sha256`.

## Reglas de entrega

- `px_entrega` es el tamano final en Unity; `max_tex <= 2048`; PNG RGBA8 sin chunks ICC/gAMA.
- `.meta` canonico Unity 6 TextureImporter (plantilla de `Assets/Sprites/BG_V2.png.meta`): Single,
  PPU 100, pivot 0.5/0.5, border 0, maxTextureSize 2048, sin mipmaps, sRGB, alphaIsTransparency,
  Bilinear, calidad 50, mismo bloque `platformSettings`. GUID deterministico
  `md5("darkvoid.screenkit/v1:{screen}:{piece_id}")` en 8-4-4-4-12:
  bg `8296d420-0f5f-ddb4-7473-2248f2431a40`,
  title `44adad6e-ffa9-a789-5d5c-0aed2d65e556`,
  btn `f9c164c7-ee41-03ac-1aef-1d9b847107b2`.
- Ledger UI: `Docs/art/deliveries-ui-v1.csv` (`pieza,sha256,autor,fecha`), `autor` = source
  (`layer`/`svg`), `fecha` = fecha de aprobacion. Manifiesto de build:
  `Docs/art/screens/splash.build.json`.
- `capture.probes` usa coordenadas del canvas 900x1900 centrado: `rect` = `[x, y, w, h]` en
  unidades de canvas (centro en 0,0, y hacia arriba); mapeo a pixel
  `(450 + x - w/2, H/2 - y - h/2, w, h)`. Rangos RGB afinados en P3 contra las capturas
  reales (`Docs/art/verify/splash/README.md`): boton en la franja naranja a la derecha del
  label `[95, -488, 40, 24]`, placa oscura en `[-280, -140, 50, 50]`, wordmark naranja en
  `[0, 10, 120, 50]`; donde aplican los 4 miden 1.000 y los dos probes de estado miden
  0.000 en el estado contrario.

## Bloque json (unico, maquina)

```json
{
  "version": 1,
  "screen": "splash",
  "scene": "Assets/Scenes/Login.unity",
  "reference": {
    "concept": "Docs/art/evidence/concepts/v12/splash.jpg",
    "wave": "v12"
  },
  "frame": {
    "authoring": "900x1900",
    "units_per_px_at_900": 1,
    "sizes": [
      "900x1900",
      "900x1600",
      "900x1950"
    ],
    "safe_core": "900x1600"
  },
  "budget": {
    "estimated_cu": 12,
    "cap_cu": 24,
    "spent_cu": 6.8
  },
  "pieces": [
    {
      "id": "ui_splash_bg_01",
      "output": "Assets/Art/UI/Splash/ui_splash_bg_01.png",
      "px": [
        1080,
        1920
      ],
      "alpha": "opaque",
      "sprite": {
        "mode": 1,
        "ppu": 100,
        "max_tex": 2048,
        "pivot": [
          0.5,
          0.5
        ],
        "border": [
          0,
          0,
          0,
          0
        ]
      },
      "provenance": {
        "source": "layer",
        "layer": {
          "workspace_id": "f961d473-cc56-4193-aad7-e2a65c0d24f4",
          "reference_set_id": "9c9955ea-f521-4fe1-b43e-9f11f699709d",
          "workflow": "run_model (base_model flux auto-picked, LoRA matchballance-style-v1 applied, modality image, 1080x1920, batch_size 4, session 47543517-15f2-4734-941d-c55f3c6ca56a, inference 4c71c441-c43d-4e27-8d26-e2c8274bda54)",
          "prompt": "Vertical 9:16 mobile game splash background, MatchBallance style. Deep dark plum-ink ground (#1A0E10 and #46324F) completely free and empty in the center. Around the outer edges and corners only: bold flat vector-style organic liquid swirl blobs in magenta (#EC0E4D), orange (#F17B10) and teal (#09A9B0), with small scattered colored dots and specks near the edges. Smooth clean shapes, crisp edges, subtle dark vignette. No character, no text, no letters, no logo, no wordmark, no dark plate, no button, no UI elements, no frame, no border.",
          "candidate_asset_id": "b8761ce1-012c-4820-88d9-23ae791145bc",
          "cu_cost": 6.8,
          "concept": "v12/splash.jpg"
        },
        "approved_piece": "Docs/art/ui/splash/approved/ui_splash_bg_01.png",
        "approved_sha256": "c9c97ee693227fdd582d1d87117b6f5f3dc25281694c97d4593af1d53cbac03e",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-15",
          "review_url": "https://luisplata.github.io/MatchBall/v16/bg_candidate_d_b8761ce1.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          1080,
          1920
        ]
      }
    },
    {
      "id": "ui_splash_title_01",
      "output": "Assets/Art/UI/Splash/ui_splash_title_01.png",
      "px": [
        840,
        600
      ],
      "alpha": "cutout",
      "sprite": {
        "mode": 1,
        "ppu": 100,
        "max_tex": 2048,
        "pivot": [
          0.5,
          0.5
        ],
        "border": [
          0,
          0,
          0,
          0
        ]
      },
      "provenance": {
        "source": "svg",
        "svg": {
          "source": "Docs/art/ui/splash/src/ui_splash_title_01.svg",
          "viewBox": "0 0 840 600"
        },
        "slot": {
          "name": "wordmark",
          "recipe": "blob-orange-v1",
          "note": "Abstract orange blob placeholder accepted for this cycle; the legal wordmark replaces this slot at the same piece id/path/px. No invented text."
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.59 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1680,
            1200
          ],
          "approved_px": [
            1680,
            1200
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/splash/approved/ui_splash_title_01@2x.png",
        "approved_sha256": "3a5fa35a8d935966bddfd73dde3a841b264e7398f6f333225e1c3c6b4f730d10",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-15",
          "review_url": "https://luisplata.github.io/MatchBall/v16/splash_title_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          840,
          600
        ]
      }
    },
    {
      "id": "ui_splash_btn_login_01",
      "output": "Assets/Art/UI/Splash/ui_splash_btn_login_01.png",
      "px": [
        300,
        110
      ],
      "alpha": "cutout",
      "sprite": {
        "mode": 1,
        "ppu": 100,
        "max_tex": 2048,
        "pivot": [
          0.5,
          0.5
        ],
        "border": [
          0,
          0,
          0,
          0
        ]
      },
      "provenance": {
        "source": "svg",
        "svg": {
          "source": "Docs/art/ui/splash/src/ui_splash_btn_login_01.svg",
          "viewBox": "0 0 300 110",
          "reference": [
            "Docs/art/ui/btn/out/btn_orange.png",
            "Docs/art/ui/btn/norm/orange.png"
          ]
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.59 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            900,
            330
          ],
          "approved_px": [
            900,
            330
          ],
          "scale": "3x"
        },
        "approved_piece": "Docs/art/ui/splash/approved/ui_splash_btn_login_01@3x.png",
        "approved_sha256": "5b0e72970394238743606d80aa66243940166dfae1f070eec6d15e2c4760043a",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-15",
          "review_url": "https://luisplata.github.io/MatchBall/v16/splash_btn_login_preview_3x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          300,
          110
        ]
      }
    }
  ],
  "nodes": [
    {
      "piece": "ui_splash_bg_01",
      "go": 1840646343,
      "path": "Canvas/BG",
      "component": "Image",
      "file_id": 1840646345,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0,
          0
        ],
        "anchorMax": [
          1,
          1
        ],
        "pos": [
          0,
          0
        ],
        "sizeDelta": [
          0,
          0
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1,
      "fitter": {
        "go": 1840646343,
        "component": 1840646347,
        "aspectMode": 4,
        "aspectRatio": 0.5625
      }
    },
    {
      "piece": "ui_splash_bg_01",
      "go": 1167615348,
      "path": "Canvas/Image",
      "component": "Image",
      "file_id": 1167615350,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0,
          0
        ],
        "anchorMax": [
          1,
          1
        ],
        "pos": [
          0,
          0
        ],
        "sizeDelta": [
          0,
          0
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1,
      "fitter": {
        "go": 1167615348,
        "component": 1167615353,
        "aspectMode": 4,
        "aspectRatio": 0.5625
      }
    },
    {
      "piece": "ui_splash_title_01",
      "go": 803886382,
      "path": "Canvas/BG/Logo",
      "component": "Image",
      "file_id": 803886384,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0.5,
          0.5
        ],
        "anchorMax": [
          0.5,
          0.5
        ],
        "pos": [
          0,
          0
        ],
        "sizeDelta": [
          840,
          600
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1
    },
    {
      "piece": "ui_splash_title_01",
      "go": 979641689,
      "path": "Canvas/Image/Title",
      "component": "Image",
      "file_id": 979641691,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0.5,
          0.5
        ],
        "anchorMax": [
          0.5,
          0.5
        ],
        "pos": [
          0,
          0
        ],
        "sizeDelta": [
          840,
          600
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1
    },
    {
      "piece": "ui_splash_btn_login_01",
      "go": 1355960627,
      "path": "Canvas/Image/Button",
      "component": "Image",
      "file_id": 1355960630,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0.5,
          0.5
        ],
        "anchorMax": [
          0.5,
          0.5
        ],
        "pos": [
          0,
          -488
        ],
        "sizeDelta": [
          300,
          110
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1,
      "button": {
        "component": 1355960629,
        "transition": 1,
        "targetGraphic": 1355960630
      },
      "label": {
        "go": 791827991,
        "component": 791827993,
        "text": "Login",
        "color": [
          1,
          1,
          1,
          1
        ],
        "fontSize": 40,
        "fontStyle": 1
      }
    }
  ],
  "invariants": {
    "forbidden_guids_in_scene": [
      "4736c360e52e04b4ebb879a11353ae4e",
      "da6c56300fee4054280942410aef5e4b",
      "ec3f8a03e58cb668bc1b11bd32449019",
      "071dedce39ee4f04cb1d4997544b809a"
    ],
    "preserve_docs": [
      438133301,
      438133302,
      438133303,
      438133304,
      438133305,
      438133306,
      803886386,
      803886387,
      941936719,
      1355960629,
      1355960632,
      1167615352
    ],
    "director_bindings": {
      "4024243491375549440": 1840646343,
      "-4618906615743236478": 803886382,
      "-8158358023846171572": 803886386,
      "7947145261375375378": 438133306
    },
    "signal_guid": "9d80f02f62de5354c91d64ea4c2fab94",
    "login_component": {
      "file_id": 941936719,
      "loginButton": 1355960629,
      "openingCinematic": 438133305
    },
    "canvases": [
      {
        "go": 438133300,
        "order": 1,
        "camera": 647124091,
        "plane": 100,
        "scaler": [
          900,
          1900,
          0
        ]
      },
      {
        "go": 1874291165,
        "order": 0,
        "camera": 647124091,
        "plane": 100,
        "scaler": [
          900,
          1900,
          0
        ]
      }
    ],
    "tap_sfx_markers": [
      1355960632,
      1167615352
    ]
  },
  "capture": {
    "fresh_dir": "Temp/screen-captures/splash",
    "baseline_dir": "Docs/art/verify/splash/capture",
    "sizes": [
      "900x1900",
      "900x1600",
      "900x1950"
    ],
    "states": [
      {
        "id": "opening",
        "show": [
          438133300
        ],
        "hide": [
          1874291165
        ]
      },
      {
        "id": "login",
        "show": [
          1874291165
        ],
        "hide": [
          438133300
        ]
      }
    ],
    "diff": {
      "pixel_tolerance": 16,
      "bad_ratio_max": 0.005,
      "mean_abs_max": 2.0
    },
    "probes": [
      {
        "state": "login",
        "rect": [
          95,
          -488,
          40,
          24
        ],
        "rgb": [
          [
            200,
            255
          ],
          [
            80,
            190
          ],
          [
            0,
            90
          ]
        ],
        "min_fraction": 0.9,
        "why": "orange pill visible only in login state"
      },
      {
        "state": "opening",
        "rect": [
          95,
          -488,
          40,
          24
        ],
        "rgb": [
          [
            25,
            110
          ],
          [
            5,
            80
          ],
          [
            25,
            120
          ]
        ],
        "min_fraction": 0.9,
        "why": "no button in opening: background plum ground"
      },
      {
        "state": "both",
        "rect": [
          -280,
          -140,
          50,
          50
        ],
        "rgb": [
          [
            15,
            85
          ],
          [
            10,
            70
          ],
          [
            20,
            100
          ]
        ],
        "min_fraction": 0.9,
        "why": "dark plate present in both states"
      },
      {
        "state": "both",
        "rect": [
          0,
          10,
          120,
          50
        ],
        "rgb": [
          [
            190,
            255
          ],
          [
            90,
            190
          ],
          [
            0,
            90
          ]
        ],
        "min_fraction": 0.9,
        "why": "orange wordmark slot present in both states"
      }
    ]
  }
}
```
