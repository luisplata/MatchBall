#!/usr/bin/env python3
"""Screen Kit v1: post-procesamiento deterministico con Pillow 13.0.0, `.meta`, ledger y manifiesto.

Pillow SOLO hace recortes, resizes, composiciones, exportacion PNG y validaciones: no dibuja
arte. El arte aprobado llega como raster en `Docs/art/ui/<screen>/approved/` con sha256 en el
contrato; este modulo lo lleva al `px_entrega` exacto (`build_screen.py`), escribe el `.meta`
Unity desde la plantilla del proyecto, actualiza `Docs/art/deliveries-ui-v1.csv` (columnas
identicas a `deliveries-v1.csv` via `art_ledger`) y el manifiesto `<screen>.build.json`.

Determinismo: RGBA8 sin chunks iCCP/gAMA, `optimize=False`, `compress_level=9`, sin timestamps;
misma entrada + mismo Pillow/zlib -> mismos bytes y mismo sha256. Los helpers de ledger
reutilizan `art_ledger.DELIVERY_COLUMNS` y `art_ledger.read_deliveries(path=...)`.

Uso:
    python -c "import sys; sys.path.insert(0,'tools/art'); import ui_screen_kit as k; print(k.MAX_TEX)"
"""

from __future__ import annotations

import csv
import hashlib
import io
import json
import re
import struct
from pathlib import Path

from PIL import Image

import art_ledger as ledger_mod
import screen_contract as sc

REPO_ROOT = Path(__file__).resolve().parents[2]
ASSET_ROOT = "Assets/Art/UI"
UI_ART = Path("Docs") / "art" / "ui"
RESAMPLE = Image.Resampling.LANCZOS
MAX_TEX = 2048
PIL_SPEC = "Pillow==13.0.0"
DELIVERIES_UI = REPO_ROOT / "Docs" / "art" / "deliveries-ui-v1.csv"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
FORBIDDEN_PNG_CHUNKS = (b"iCCP", b"gAMA")


class KitError(Exception):
    """Error de post-procesamiento o de manifiesto/meta."""


class MetaError(KitError):
    """El `.meta` existente tiene otro GUID o no se puede leer."""


def _number_token(value: object) -> str:
    if isinstance(value, bool):
        raise ValueError("boolean is not a number token")
    if isinstance(value, int):
        return str(value)
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def _rebuild(img: Image.Image) -> Image.Image:
    """Copia RGBA8 limpia: descarta `.info`/ICC/y metadata del objeto original."""
    rgba = img if img.mode == "RGBA" else img.convert("RGBA")
    return Image.frombytes("RGBA", rgba.size, rgba.tobytes())


def open_rgba(path: Path) -> Image.Image:
    """Abre un PNG/imagen como RGBA8 limpio (sin ICC/info heredados)."""
    with Image.open(path) as handle:
        handle.load()
        return _rebuild(handle)


def to_srgb_rgba8(img: Image.Image) -> Image.Image:
    """Normaliza a RGBA8 (los PNG de Pillow RGBA son 8 bits por canal)."""
    return _rebuild(img)


def op_fit(img: Image.Image, to, fit: str = "cover", resample: str = "lanczos") -> Image.Image:
    """Escala a `to` (ancho, alto). cover = escala max + recorte central; contain = escala min
    sin pad (solo si el aspecto coincide dentro de 1 px); stretch = estira (solo declarado)."""
    if resample != "lanczos":
        raise ValueError("unsupported resample %r" % (resample,))
    tw, th = int(to[0]), int(to[1])
    if tw <= 0 or th <= 0:
        raise ValueError("target size must be positive")
    w, h = img.size
    if (w, h) == (tw, th):
        return _rebuild(img)
    if fit == "stretch":
        return _rebuild(img.resize((tw, th), RESAMPLE))
    if fit == "cover":
        scale = max(tw / w, th / h)
        nw = max(tw, int(round(w * scale)))
        nh = max(th, int(round(h * scale)))
        resized = img.resize((nw, nh), RESAMPLE)
        left = (nw - tw) // 2
        top = (nh - th) // 2
        return _rebuild(resized.crop((left, top, left + tw, top + th)))
    if fit == "contain":
        scale = min(tw / w, th / h)
        nw = max(1, int(round(w * scale)))
        nh = max(1, int(round(h * scale)))
        if abs(nw - tw) > 1 or abs(nh - th) > 1:
            raise ValueError("contain requires matching aspect within 1 px: %dx%d -> %dx%d vs %dx%d"
                             % (w, h, nw, nh, tw, th))
        resized = img.resize((nw, nh), RESAMPLE) if (nw, nh) != (w, h) else img
        if (nw, nh) == (tw, th):
            return _rebuild(resized)
        canvas = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
        canvas.paste(resized, ((tw - nw) // 2, (th - nh) // 2))
        return _rebuild(canvas)
    raise ValueError("unsupported fit mode %r" % (fit,))


def op_trim_alpha(img: Image.Image) -> Image.Image:
    """Recorta al bounding box del canal alfa (error si la imagen es completamente transparente)."""
    bbox = img.getchannel("A").getbbox()
    if bbox is None:
        raise ValueError("trim_alpha: image is fully transparent")
    return _rebuild(img.crop(bbox))


def op_composite(to, layers: list[dict], root: Path = REPO_ROOT) -> Image.Image:
    """Compone capas sobre un canvas transparente de `to` px. Cada capa: `path` + una de
    `rect:[x,y,w,h]`, `center:[x,y]`, `cover: true`."""
    tw, th = int(to[0]), int(to[1])
    canvas = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    root = Path(root)
    for layer in layers:
        img = open_rgba(root / layer["path"])
        if layer.get("cover"):
            placed = op_fit(img, (tw, th), "cover", "lanczos")
            pos = (0, 0)
        elif "rect" in layer:
            x, y, lw, lh = (int(v) for v in layer["rect"])
            if lw <= 0 or lh <= 0:
                raise ValueError("composite rect must be positive")
            placed = img if img.size == (lw, lh) else img.resize((lw, lh), RESAMPLE)
            pos = (x, y)
        elif "center" in layer:
            cx, cy = (int(v) for v in layer["center"])
            placed = img
            pos = (int(cx - img.width // 2), int(cy - img.height // 2))
        else:
            raise ValueError("composite layer needs rect, center or cover")
        if pos[0] < 0 or pos[1] < 0 or pos[0] + placed.width > tw or pos[1] + placed.height > th:
            raise ValueError("composite layer outside canvas: %s at %s" % (layer["path"], pos))
        canvas.alpha_composite(placed, (pos[0], pos[1]))
    return _rebuild(canvas)


def assert_alpha(img: Image.Image, rule: str) -> None:
    """opaque: alfa minimo 255. cutout: 4 esquinas alfa 0 y bbox no vacio >= 20% del canvas."""
    width, height = img.size
    alpha = img.getchannel("A")
    if rule == "opaque":
        minimum = alpha.getextrema()[0]
        if minimum != 255:
            raise ValueError("ALPHA-OPAQUE: min alpha is %d, expected 255" % minimum)
        return
    if rule == "cutout":
        corners = ((0, 0), (width - 1, 0), (0, height - 1), (width - 1, height - 1))
        for point in corners:
            value = alpha.getpixel(point)
            if value != 0:
                raise ValueError("ALPHA-CUTOUT: corner %s alpha is %d, expected 0" % (point, value))
        bbox = alpha.getbbox()
        if bbox is None:
            raise ValueError("ALPHA-CUTOUT: image is fully transparent")
        area = (bbox[2] - bbox[0]) * (bbox[3] - bbox[1])
        if area < 0.20 * width * height:
            raise ValueError("ALPHA-CUTOUT: opaque bbox covers %.1f%% (< 20%%)"
                             % (100.0 * area / (width * height)))
        return
    raise ValueError("unknown alpha rule %r" % (rule,))


def png_bytes(img: Image.Image) -> bytes:
    """Serializa RGBA8 deterministico sin iCCP/gAMA; verifica IHDR (8-bit, colorType 6)."""
    clean = to_srgb_rgba8(img)
    buffer = io.BytesIO()
    clean.save(buffer, format="PNG", optimize=False, compress_level=9)
    data = buffer.getvalue()
    if data[:8] != PNG_SIGNATURE:
        raise KitError("exported bytes are not a PNG")
    offset = 8
    saw_ihdr = False
    while offset + 8 <= len(data):
        length, chunk_type = struct.unpack(">I4s", data[offset:offset + 8])
        chunk_data = data[offset + 8:offset + 8 + length]
        if chunk_type == b"IHDR":
            saw_ihdr = True
            width, height, bit_depth, color_type = struct.unpack(">IIBB", chunk_data[:10])
            if bit_depth != 8 or color_type != 6:
                raise KitError("PNG-IHDR: expected bitDepth 8 / colorType 6, got %d / %d"
                               % (bit_depth, color_type))
        if chunk_type in FORBIDDEN_PNG_CHUNKS:
            raise KitError("PNG-CHUNK: forbidden chunk %s" % chunk_type.decode("ascii"))
        offset += 12 + length
    if not saw_ihdr:
        raise KitError("PNG-IHDR: missing IHDR")
    return data


def export_png(img: Image.Image, path: Path) -> str:
    """Escribe el PNG (solo si hace falta) y devuelve su sha256."""
    data = png_bytes(img)
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return hashlib.sha256(data).hexdigest()


META_TEMPLATE = """fileFormatVersion: 2
guid: __GUID__
TextureImporter:
  internalIDToNameTable: []
  externalObjects: {}
  serializedVersion: 13
  mipmaps:
    mipMapMode: 0
    enableMipMap: 0
    sRGBTexture: 1
    linearTexture: 0
    fadeOut: 0
    borderMipMap: 0
    mipMapsPreserveCoverage: 0
    alphaTestReferenceValue: 0.5
    mipMapFadeDistanceStart: 1
    mipMapFadeDistanceEnd: 3
  bumpmap:
    convertToNormalMap: 0
    externalNormalMap: 0
    heightScale: 0.25
    normalMapFilter: 0
    flipGreenChannel: 0
  isReadable: 0
  streamingMipmaps: 0
  streamingMipmapsPriority: 0
  vTOnly: 0
  ignoreMipmapLimit: 0
  grayScaleToAlpha: 0
  generateCubemap: 6
  cubemapConvolution: 0
  seamlessCubemap: 0
  textureFormat: 1
  maxTextureSize: __MAXTEX__
  textureSettings:
    serializedVersion: 2
    filterMode: 1
    aniso: 1
    mipBias: 0
    wrapU: 1
    wrapV: 1
    wrapW: 1
  nPOTScale: 0
  lightmap: 0
  compressionQuality: 50
  spriteMode: 1
  spriteExtrude: 1
  spriteMeshType: 1
  alignment: 0
  spritePivot: {x: __PIVOT_X__, y: __PIVOT_Y__}
  spritePixelsToUnits: __PPU__
  spriteBorder: {x: __BORDER_X__, y: __BORDER_Y__, z: __BORDER_Z__, w: __BORDER_W__}
  spriteGenerateFallbackPhysicsShape: 1
  alphaUsage: 1
  alphaIsTransparency: 1
  spriteTessellationDetail: -1
  textureType: 8
  textureShape: 1
  singleChannelComponent: 0
  flipbookRows: 1
  flipbookColumns: 1
  maxTextureSizeSet: 0
  compressionQualitySet: 0
  textureFormatSet: 0
  ignorePngGamma: 0
  applyGammaDecoding: 0
  swizzle: 50462976
  cookieLightType: 0
  platformSettings:
  - serializedVersion: 4
    buildTarget: DefaultTexturePlatform
    maxTextureSize: __MAXTEX__
    resizeAlgorithm: 0
    textureFormat: -1
    textureCompression: 1
    compressionQuality: 50
    crunchedCompression: 0
    allowsAlphaSplitting: 0
    overridden: 0
    ignorePlatformSupport: 0
    androidETC2FallbackOverride: 0
    forceMaximumCompressionQuality_BC6H_BC7: 0
  - serializedVersion: 4
    buildTarget: iOS
    maxTextureSize: __MAXTEX__
    resizeAlgorithm: 0
    textureFormat: -1
    textureCompression: 1
    compressionQuality: 50
    crunchedCompression: 0
    allowsAlphaSplitting: 0
    overridden: 0
    ignorePlatformSupport: 0
    androidETC2FallbackOverride: 0
    forceMaximumCompressionQuality_BC6H_BC7: 0
  - serializedVersion: 4
    buildTarget: Android
    maxTextureSize: __MAXTEX__
    resizeAlgorithm: 0
    textureFormat: -1
    textureCompression: 1
    compressionQuality: 50
    crunchedCompression: 0
    allowsAlphaSplitting: 0
    overridden: 0
    ignorePlatformSupport: 0
    androidETC2FallbackOverride: 0
    forceMaximumCompressionQuality_BC6H_BC7: 0
  - serializedVersion: 4
    buildTarget: Standalone
    maxTextureSize: __MAXTEX__
    resizeAlgorithm: 0
    textureFormat: -1
    textureCompression: 1
    compressionQuality: 50
    crunchedCompression: 0
    allowsAlphaSplitting: 0
    overridden: 0
    ignorePlatformSupport: 0
    androidETC2FallbackOverride: 0
    forceMaximumCompressionQuality_BC6H_BC7: 0
  - serializedVersion: 4
    buildTarget: WebGL
    maxTextureSize: __MAXTEX__
    resizeAlgorithm: 0
    textureFormat: -1
    textureCompression: 1
    compressionQuality: 50
    crunchedCompression: 0
    allowsAlphaSplitting: 0
    overridden: 0
    ignorePlatformSupport: 0
    androidETC2FallbackOverride: 0
    forceMaximumCompressionQuality_BC6H_BC7: 0
  - serializedVersion: 4
    buildTarget: WindowsStoreApps
    maxTextureSize: __MAXTEX__
    resizeAlgorithm: 0
    textureFormat: -1
    textureCompression: 1
    compressionQuality: 50
    crunchedCompression: 0
    allowsAlphaSplitting: 0
    overridden: 0
    ignorePlatformSupport: 0
    androidETC2FallbackOverride: 0
    forceMaximumCompressionQuality_BC6H_BC7: 0
  spriteSheet:
    serializedVersion: 2
    sprites: []
    outline: []
    customData: 
    physicsShape: []
    bones: []
    spriteID: 5e97eb03825dee720800000000000000
    internalID: 0
    vertices: []
    indices: 
    edges: []
    weights: []
    secondaryTextures: []
    spriteCustomMetadata:
      entries: []
    nameFileIdTable: {}
  mipmapLimitGroupName: 
  pSDRemoveMatte: 0
  userData: 
  assetBundleName: 
  assetBundleVariant: 
"""

GUID_LINE_RE = re.compile(r"^guid:\s*([0-9a-fA-F]{32})\s*$", re.MULTILINE)


def meta_text(guid: str, piece: dict) -> str:
    """YAML canonico de Unity 6 TextureImporter (plantilla de BG_V2.png.meta, Single limpio)."""
    hex_guid = sc.guid_hex(guid)
    if not re.match(r"^[0-9a-f]{32}$", hex_guid):
        raise ValueError("invalid guid %r" % (guid,))
    sprite = piece["sprite"]
    pivot = sprite["pivot"]
    border = sprite["border"]
    replacements = {
        "__GUID__": hex_guid,
        "__MAXTEX__": _number_token(sprite["max_tex"]),
        "__PIVOT_X__": _number_token(pivot[0]),
        "__PIVOT_Y__": _number_token(pivot[1]),
        "__PPU__": _number_token(sprite["ppu"]),
        "__BORDER_X__": _number_token(border[0]),
        "__BORDER_Y__": _number_token(border[1]),
        "__BORDER_Z__": _number_token(border[2]),
        "__BORDER_W__": _number_token(border[3]),
    }
    text = META_TEMPLATE
    for token, value in replacements.items():
        text = text.replace(token, value)
    return text


def meta_guid(path: Path) -> str:
    """Lee el `guid:` de un `.meta` existente (32 hex) o levanta MetaError."""
    path = Path(path)
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError as error:
        raise MetaError("%s: cannot read meta: %s" % (path, error)) from None
    match = GUID_LINE_RE.search(text)
    if not match:
        raise MetaError("%s: no guid line found" % path)
    return match.group(1).lower()


def write_meta(path: Path, text: str, guid: str | None = None) -> bool:
    """Escribe el `.meta` solo si no existe. Si existe: exige el mismo GUID y lo deja intacto
    (Unity puede haber reserializado otras claves). Devuelve True si escribio."""
    path = Path(path)
    if path.is_file():
        existing = meta_guid(path)
        if guid is not None and existing != sc.guid_hex(guid):
            raise MetaError("%s: existing guid %s != expected %s"
                            % (path.name, existing, sc.guid_hex(guid)))
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))
    return True


def deliveries_path(root: Path = REPO_ROOT) -> Path:
    return Path(root) / "Docs" / "art" / "deliveries-ui-v1.csv"


def upsert_deliveries(rows: list[dict], path: Path = DELIVERIES_UI, write: bool = True) -> bool:
    """Upsert por `pieza` en el ledger UI (`pieza,sha256,autor,fecha`), ordenado y LF.
    Reutiliza las columnas de `art_ledger` y su lector. Devuelve True si reescribio (o si
    reescribiria cuando `write=False`, usado por --dry-run)."""
    path = Path(path)
    columns = ledger_mod.DELIVERY_COLUMNS
    index: dict[str, dict] = {}
    for row in ledger_mod.read_deliveries(path):
        index[(row.get("pieza") or "").strip()] = {column: (row.get(column) or "").strip()
                                                  for column in columns}
    for row in rows:
        normalized = {column: str(row.get(column, "")).strip() for column in columns}
        if not normalized["pieza"]:
            raise KitError("delivery row without pieza")
        index[normalized["pieza"]] = normalized
    text_buffer = io.StringIO()
    writer = csv.writer(text_buffer, lineterminator="\n")
    writer.writerow(columns)
    for key in sorted(index):
        writer.writerow([index[key][column] for column in columns])
    data = text_buffer.getvalue().encode("utf-8")
    if path.is_file() and path.read_bytes() == data:
        return False
    if not write:
        return True
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return True


def manifest_path(screen: str, root: Path = REPO_ROOT) -> Path:
    return Path(root) / "Docs" / "art" / "screens" / ("%s.build.json" % screen)


def read_manifest(screen: str, root: Path = REPO_ROOT) -> dict:
    path = manifest_path(screen, root)
    if not path.is_file():
        return {"screen": screen, "pieces": {}}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise KitError("%s: cannot read build manifest: %s" % (path, error)) from None
    if not isinstance(data, dict) or not isinstance(data.get("pieces"), dict):
        raise KitError("%s: invalid build manifest structure" % path)
    return data


def manifest_bytes(manifest: dict) -> bytes:
    return (json.dumps(manifest, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")


def write_manifest(screen: str, manifest: dict, root: Path = REPO_ROOT) -> bool:
    """Escribe `<screen>.build.json` (claves ordenadas, LF) solo si cambio. Devuelve True si escribio."""
    path = manifest_path(screen, root)
    data = manifest_bytes(manifest)
    if path.is_file() and path.read_bytes() == data:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return True
