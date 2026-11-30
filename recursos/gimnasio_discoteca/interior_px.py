"""Gimnasio Discoteca (mapa 20, 31x23): la sala pasa a pixel art nitido a su tamano (PixelLab, image_to_pixelart fiel,
4 cuadrantes de 512x384 cosidos) y se rehacen su tileset y las imagenes del plugin 039_Discoteca que salen de la sala.
   python3 interior_px.py <sala_px.png 992x736> <mapa actual dibujado.png> <carpeta del juego> <salida> [--escribir]

- La sala nueva sale 1 px mas baja que la de antes: se sube 1 px para que todo caiga donde dice el plugin.
- Focos: el mapa no los lleva (los pinta el plugin). Se recortan de la sala nueva (nitidos) en el sitio y forma de los
  foco0-5 de antes (y lo que no es madera alrededor), y en el mapa se tapan con la madera de su fila.
- brillan.png: los pixeles nuevos con el alfa de antes (mismos sitios). brillan_halo, oscuridad y el resto: igual.
- bola00-23: el brillo de cada fotograma de antes (fotograma / bola quieta) aplicado a la bola nueva.
- Mapa: cada casilla, su tile nuevo con el MISMO paso y prioridad que el de antes; la bola de la capa 2, con su forma.
"""
import colorsys
import os
import shutil
import sys
import time

import numpy as np

sys.path.insert(0, "/mnt/c/Users/david.martinez/pkmn-devkit")
from devkit.rxdata import marshal  # noqa: E402
from PIL import Image  # noqa: E402

SALA, ACTUAL, JUEGO, SALIDA = sys.argv[1:5]
ESCRIBIR = "--escribir" in sys.argv
T = 32
PIC = os.path.join(JUEGO, "Graphics", "Pictures", "Discoteca")
TS_PNG = os.path.join(JUEGO, "Graphics", "Tilesets", "Gimnasio_Discoteca.png")
os.makedirs(SALIDA, exist_ok=True)

nueva = Image.open(SALA).convert("RGB")
a = np.asarray(nueva).copy()
a = np.vstack([a[1:], a[-1:]])                       # 1 px arriba
N = a.astype(np.int32)
VIEJA = np.asarray(Image.open(ACTUAL).convert("RGB")).astype(np.int32)
H, W = N.shape[:2]


def hsv(p):
    return colorsys.rgb_to_hsv(*(v / 255 for v in p[:3]))


def es_madera(p):
    h, s, v = hsv(p)
    return 0.0 <= h < 0.13 and s > 0.3 and v > 0.25


# --- focos: recorte nitido y madera en su sitio ---
PIES = [(307.0, 280.0), (378.0, 280.0), (427.0, 280.0), (566.5, 280.0), (616.5, 280.0), (687.0, 280.0)]
focos_nuevos = []
for i, (px, py) in enumerate(PIES):
    viejo = Image.open(os.path.join(PIC, f"foco{i}.png")).convert("RGBA")
    w, h = viejo.size
    x0, y0 = int(round(px - w / 2)), int(py - h)
    alfa = np.asarray(viejo.getchannel("A")) > 0
    caja = N[y0:y0 + h, x0:x0 + w]
    no_madera = np.array([[not es_madera(caja[y, x]) for x in range(w)] for y in range(h)])
    cerca = alfa.copy()                                 # el alfa de antes, 2 px mas ancho
    for _ in range(2):
        cerca = cerca | np.roll(cerca, 1, 0) | np.roll(cerca, -1, 0) | np.roll(cerca, 1, 1) | np.roll(cerca, -1, 1)
    m = alfa | (no_madera & cerca)
    rgba = np.zeros((h, w, 4), np.uint8)
    rgba[..., :3] = caja
    madera = ~no_madera
    rgba[..., 3] = (m & ~madera) * 255                  # sin el borde de madera que se colaba
    focos_nuevos.append(Image.fromarray(rgba, "RGBA"))
    # tapar en el mapa: madera de la misma fila, del lado que sea madera
    for y in range(h):
        for x in range(w):
            if m[y, x]:
                for dx in (w + 4, -(w + 4), 2 * w, -2 * w):
                    sx = x0 + x + dx
                    if 0 <= sx < W and es_madera(N[y0 + y, sx]):
                        N[y0 + y, x0 + x] = N[y0 + y, sx]
                        break

# --- brillan: lo nuevo con el alfa de antes ---
bv = np.asarray(Image.open(os.path.join(PIC, "brillan.png")).convert("RGBA"))
br = np.zeros_like(bv)
br[..., :3] = a[..., :3]
br[..., 3] = bv[..., 3]
brillan = Image.fromarray(br, "RGBA")

# --- bola: el brillo de cada fotograma de antes sobre la bola nueva ---
BX, BY = 448, 352
quieta_vieja = VIEJA[BY:BY + 96, BX:BX + 96].astype(np.float32)
quieta_nueva = np.asarray(Image.fromarray(a)).astype(np.float32)[BY:BY + 96, BX:BX + 96]
bolas = []
for k in range(24):
    f = np.asarray(Image.open(os.path.join(PIC, "bola%02d.png" % k)).convert("RGBA")).astype(np.float32)
    razon = (f[..., :3] + 4) / (quieta_vieja + 4)
    rgb = np.clip(quieta_nueva * razon, 0, 255)
    out = np.dstack([rgb, f[..., 3:]]).astype(np.uint8)
    bolas.append(Image.fromarray(out, "RGBA"))

# --- tileset y mapa ---
DATA = os.path.join(JUEGO, "Data")
mapa = marshal.load_file(os.path.join(DATA, "Map020.rxdata"))
tilesets = marshal.load_file(os.path.join(DATA, "Tilesets.rxdata"))
ts = tilesets[51]
D, P, Q, TT = mapa["data"], ts["passages"], ts["priorities"], ts["terrain_tags"]
hoja_vieja = Image.open(TS_PNG).convert("RGBA")
MW, MH = D.xsize, D.ysize
assert (MW * T, MH * T) == (W, H)
sala = Image.fromarray(N.astype(np.uint8)).convert("RGBA")

tiles, paso, prio, terreno, indice = [], [], [], [], {}


def tile_nuevo(img, pas, pri, ter):
    clave = (img.tobytes(), pas, pri, ter)
    if clave not in indice:
        indice[clave] = 384 + len(tiles)
        tiles.append(img); paso.append(pas); prio.append(pri); terreno.append(ter)
    return indice[clave]


nuevo_data = [0] * (MW * MH * 3)
for y in range(MH):
    for x in range(MW):
        celda = sala.crop((x * T, y * T, x * T + T, y * T + T))
        t0 = D[x, y, 0]
        nuevo_data[x + y * MW] = tile_nuevo(celda, P[t0], Q[t0], TT[t0])
        t2 = D[x, y, 2]
        if t2:
            i = t2 - 384
            forma = hoja_vieja.crop(((i % 8) * T, (i // 8) * T, (i % 8) * T + T, (i // 8) * T + T)).getchannel("A")
            arriba = celda.copy()
            arriba.putalpha(forma)
            nuevo_data[x + y * MW + 2 * MW * MH] = tile_nuevo(arriba, P[t2], Q[t2], TT[t2])
        assert D[x, y, 1] == 0
filas = (len(tiles) + 7) // 8
hoja = Image.new("RGBA", (8 * T, filas * T))
for k, im in enumerate(tiles):
    hoja.paste(im, ((k % 8) * T, (k // 8) * T))
print(f"tiles: {len(tiles)} (antes {hoja_vieja.height // T * 8}), tileset {hoja.size}")

# --- vista previa ---
prev = Image.new("RGBA", (W, H), (0, 0, 0, 255))
for z in (0, 2):
    for y in range(MH):
        for x in range(MW):
            t = nuevo_data[x + y * MW + z * MW * MH]
            if t:
                k = t - 384
                prev.alpha_composite(hoja.crop(((k % 8) * T, (k // 8) * T, (k % 8) * T + T, (k // 8) * T + T)), (x * T, y * T))
prev.convert("RGB").save(os.path.join(SALIDA, "mapa20_previa.png"))
fichas = Image.new("RGBA", (6 * 40, 44), (40, 40, 40, 255))
for i, f in enumerate(focos_nuevos):
    fichas.alpha_composite(f, (i * 40, 2))
fichas.resize((fichas.width * 3, fichas.height * 3), Image.NEAREST).save(os.path.join(SALIDA, "focos_nuevos.png"))
bolas[0].resize((288, 288), Image.NEAREST).save(os.path.join(SALIDA, "bola00_nueva.png"))
print("previa en", SALIDA)

if ESCRIBIR:
    copia = os.path.join(JUEGO, "..", "recursos", "gimnasio_discoteca", "copias", time.strftime("%Y%m%d_%H%M%S"))
    os.makedirs(os.path.join(copia, "Discoteca"), exist_ok=True)
    for f in (os.path.join(DATA, "Map020.rxdata"), os.path.join(DATA, "Tilesets.rxdata"), TS_PNG):
        shutil.copy2(f, copia)
    for n in ["brillan.png"] + [f"foco{i}.png" for i in range(6)] + ["bola%02d.png" % k for k in range(24)]:
        shutil.copy2(os.path.join(PIC, n), os.path.join(copia, "Discoteca"))
    D.values = nuevo_data
    total = 384 + len(tiles)
    for tabla, vals in ((P, paso), (Q, prio), (TT, terreno)):
        tabla.values = tabla.values[:384] + vals
        tabla.xsize = total
    marshal.dump_file(os.path.join(DATA, "Map020.rxdata"), mapa)
    marshal.dump_file(os.path.join(DATA, "Tilesets.rxdata"), tilesets)
    hoja.save(TS_PNG)
    brillan.save(os.path.join(PIC, "brillan.png"))
    for i, f in enumerate(focos_nuevos):
        f.save(os.path.join(PIC, f"foco{i}.png"))
    for k, b in enumerate(bolas):
        b.save(os.path.join(PIC, "bola%02d.png" % k))
    print("escrito; copia de lo anterior en", os.path.normpath(copia))
