"""Recorta el tren de Firefly (hoja 4 filas sobre verde #00FF00), lo alinea y lo reduce a la escala del juego.

  python3 cortar_tren.py <hoja de Firefly> <carpeta de salida>

Sale tren_nativo_0..3.png (a tamano de Firefly, sin el verde), tren_juego_0..3.png (reducidos: alto = 3 casillas = 96 px) y previa_tren_sobre_la_via.png.
Los 4 fotogramas quedan alineados por el borde izquierdo y la parte de abajo, para que la vibracion y las luces no muevan el tren.
"""
import os
import sys

import numpy as np
from PIL import Image

ORIGEN, SALIDA = sys.argv[1], sys.argv[2]
AQUI = os.path.dirname(os.path.abspath(__file__))
os.makedirs(SALIDA, exist_ok=True)
a = np.array(Image.open(ORIGEN).convert("RGB")).astype(int)
H, W, _ = a.shape
verdor = a[..., 1] - np.maximum(a[..., 0], a[..., 2])          # lo verde del fondo (255) frente a lo gris del tren
alfa = np.clip((140 - verdor) / 80.0, 0, 1)                      # >140 verde puro = transparente; <60 = tren
rgb = a.copy()
orilla = (verdor > 20) & (alfa > 0)
rgb[..., 1] = np.where(orilla, np.minimum(a[..., 1], np.maximum(a[..., 0], a[..., 2]) + 10), a[..., 1])    # quita el verde que se mete en el borde
img = np.dstack([rgb.clip(0, 255), (alfa * 255).astype(int)]).astype(np.uint8)
im = Image.fromarray(img, "RGBA")
filas = alfa.max(axis=1) > 0.5
runs, y = [], 0
while y < H:
    if filas[y]:
        y1 = y
        while y1 + 1 < H and filas[y1 + 1]:
            y1 += 1
        runs.append((y, y1 + 1)); y = y1 + 1
    else:
        y += 1
runs = [r for r in runs if r[1] - r[0] > 60]
assert len(runs) == 4, runs
recortes = []
for (y0, y1) in runs:
    fila = im.crop((0, y0, W, y1))
    bb = fila.getchannel("A").point(lambda v: 255 if v > 128 else 0).getbbox()
    recortes.append(fila.crop(bb))
ancho = min(r.width for r in recortes)
alto = max(r.height for r in recortes)
nativos = []
for i, r in enumerate(recortes):
    lienzo = Image.new("RGBA", (ancho, alto), (0, 0, 0, 0))
    lienzo.paste(r.crop((0, 0, ancho, r.height)), (0, alto - r.height))      # borde izquierdo y base alineados
    lienzo.save(os.path.join(SALIDA, "tren_nativo_%d.png" % i))
    nativos.append(lienzo)
f = 96 / alto
juego = []
for i, n in enumerate(nativos):
    g = n.resize((round(n.width * f), 96), Image.LANCZOS)
    g.save(os.path.join(SALIDA, "tren_juego_%d.png" % i)); juego.append(g)
print("nativo", ancho, "x", alto, "-> juego", juego[0].size, "(%.1f casillas de largo)" % (juego[0].width / 32))
# previa sobre la via del mapa 46 (1280x448; la via ocupa las filas 11-13 = y 352-448)
mapa = Image.open(os.path.join(AQUI, "metro_1280x448.png")).convert("RGBA")
for k, x in enumerate((60, 250)):
    pass
mapa.alpha_composite(juego[0], (140, 352))
mapa.convert("RGB").save(os.path.join(SALIDA, "previa_tren_sobre_la_via.png"))
