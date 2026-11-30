"""Boca del tunel de la Ruta 4 (mapa 14): la montaña de siempre con el arco nuevo de PixelLab (boca_nueva.png,
referencia de estilo: la casa verde de Exterior1) metido dentro.
   python3 boca.py <previa.png> [--escribir]
- Del dibujo solo se usa el arco, la boca y el suelo de dentro (forma: circulo + rectangulo); el resto es la montaña.
- El arco queda en x 13.4-17.6 y su umbral en la fila 6: las entradas (eventos 5-7) pasan de la fila 5 a la 6 y los
  traslados del mapa 15 llegan a (14-16, 7). Paso: (14-16, 6-7) pisables; (14-16, 5), dentro del arco, bloqueadas.
- Las casillas tocadas se aplanan (capas 0-2 + arco) en tiles nuevos al final del tileset 24, en la capa 0.
"""
import os
import shutil
import sys
import time

sys.path.insert(0, "/mnt/c/Users/david.martinez/pkmn-devkit")
from devkit.rxdata import marshal  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
J = os.path.join(AQUI, "..", "..", "Pokémon Ostinato") + "/"
DATA = J + "Data/"
TS_PNG = J + "Graphics/Tilesets/ExteriorBosqueCeleste.png"
T = 32
DX, DY = 326, -53                 # del dibujo (recortado a su caja) al mapa, en pixeles
PISABLES = {(x, y) for x in (14, 15, 16) for y in (6, 7)}
BLOQUEADAS = {(x, 5) for x in (14, 15, 16)}

arco = Image.open(os.path.join(AQUI, "boca_nueva.png")).convert("RGBA")
arco = arco.crop(arco.getbbox())
forma = Image.new("L", arco.size, 0)
d = ImageDraw.Draw(forma)
d.ellipse([96, 88, 244, 236], fill=255)
d.rectangle([96, 162, 244, 252], fill=255)
d.rectangle([112, 252, 228, 7 * T - DY - 1], fill=255)        # el suelo, hasta el pie de la montaña (fila 7)
arco.putalpha(Image.composite(arco.getchannel("A"), Image.new("L", arco.size, 0), forma))
capa = Image.new("RGBA", (40 * T, 12 * T))
capa.alpha_composite(arco, (DX, DY + 0) if DY >= 0 else (DX, 0), (0, -DY) if DY < 0 else (0, 0))

mapa = marshal.load_file(DATA + "Map014.rxdata")
tilesets = marshal.load_file(DATA + "Tilesets.rxdata")
ts = tilesets[24]
P, Q, TT = ts["passages"], ts["priorities"], ts["terrain_tags"]
D = mapa["data"]
W, H = D.xsize, D.ysize
V = list(D.values)
hoja = Image.open(TS_PNG).convert("RGBA")
base = 384 + hoja.height // T * 8


def tile(t):
    i = t - 384
    return hoja.crop(((i % 8) * T, (i // 8) * T, (i % 8) * T + T, (i // 8) * T + T))


def bloqueada(x, y):
    for z in (2, 1, 0):
        t = D[x, y, z]
        if not t:
            continue
        if P[t] & 0x0f == 0x0f:
            return True
        if Q[t] == 0:
            return False
    return False


nuevos, paso = [], []
for y in range(12):
    for x in range(40):
        pieza = capa.crop((x * T, y * T, x * T + T, y * T + T))
        if not pieza.getbbox():
            continue
        celda = Image.new("RGBA", (T, T))
        for z in range(3):
            if D[x, y, z] >= 384:
                celda.alpha_composite(tile(D[x, y, z]))
        celda.alpha_composite(pieza)
        nuevos.append(celda)
        b = (bloqueada(x, y) or (x, y) in BLOQUEADAS) and (x, y) not in PISABLES
        paso.append(0x0f if b else 0)
        V[x + y * W] = base + len(nuevos) - 1
        V[x + y * W + W * H] = V[x + y * W + 2 * W * H] = 0
filas = (len(nuevos) + 7) // 8
hoja2 = Image.new("RGBA", (hoja.width, hoja.height + filas * T))
hoja2.paste(hoja, (0, 0))
for k, c in enumerate(nuevos):
    hoja2.paste(c, ((k % 8) * T, hoja.height + (k // 8) * T))
assert hoja2.height <= 32768
print("casillas cambiadas", len(nuevos), "hoja", hoja2.size)

prev = Image.new("RGBA", (16 * T, 13 * T))
for z in range(3):
    for y in range(13):
        for x in range(7, 23):
            t = V[x + y * W + z * W * H]
            if t >= 384:
                i = t - 384
                prev.alpha_composite(hoja2.crop(((i % 8) * T, (i // 8) * T, (i % 8) * T + T, (i // 8) * T + T)),
                                     ((x - 7) * T, y * T))
kaia = Image.open(J + "Graphics/Characters/kaia.png").convert("RGBA").crop((0, 192, 64, 256))   # de espaldas
prev.alpha_composite(kaia, ((15 - 7) * T - 16, 8 * T - 64))
prev.resize((prev.width * 2, prev.height * 2), Image.NEAREST).save(sys.argv[1])

if "--escribir" in sys.argv:
    copia = os.path.join(AQUI, "copias", time.strftime("%Y%m%d_%H%M%S"))
    os.makedirs(copia, exist_ok=True)
    for f in (DATA + "Map014.rxdata", DATA + "Map015.rxdata", DATA + "Tilesets.rxdata", TS_PNG):
        shutil.copy2(f, copia)
    D.values = V
    n = base - 384
    for tabla, vals in ((P, paso), (Q, [0] * len(paso)), (TT, [0] * len(paso))):
        tabla.values = tabla.values[:384 + n] + [0] * (384 + n - len(tabla.values)) + vals
        tabla.xsize = 384 + n + len(paso)
    for i in (5, 6, 7):
        assert mapa["events"][i]["y"] == 5
        mapa["events"][i]["y"] = 6
    m15 = marshal.load_file(DATA + "Map015.rxdata")
    for e in m15["events"].values():
        for pg in e["pages"]:
            for c in pg["list"]:
                pr = c["parameters"]
                if c["code"] == 201 and pr[0] == 0 and pr[1] == 14 and pr[3] == 6:
                    pr[3] = 7
    marshal.dump_file(DATA + "Map015.rxdata", m15)
    marshal.dump_file(DATA + "Map014.rxdata", mapa)
    marshal.dump_file(DATA + "Tilesets.rxdata", tilesets)
    hoja2.save(TS_PNG)
    print("escrito; copia en", copia)
