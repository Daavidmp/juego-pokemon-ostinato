"""Teatro por dentro (mapa 13) en nitido, version buena: el dibujo es pixel art a x2 (cada pixel = 2x2 del mapa),
asi que se reduce a su tamaño real (480x496, teatro_nativo_original.png), se pasa por PixelLab image_to_pixelart
(fiel, fuerza 100 -> teatro_nativo_pixellab.png), se le devuelve el color de antes (desenfoque 4), se le quitan las motas (motas.py) y se amplia x2
sin suavizar. La primera version (nitido.py a tamaño de mapa) rompia la rejilla de 2x2 y dejaba zonas blandas.
   python3 teatro_nativo.py [--escribir]
Capa 0: el dibujo nuevo. Capas 1-2 (lo que tapa a Kaia): el dibujo nuevo con su forma de antes. Paso y eventos igual.
"""
import os
import shutil
import sys
import time
from collections import Counter

import numpy as np

sys.path.insert(0, "/mnt/c/Users/david.martinez/pkmn-devkit")
from devkit.rxdata import marshal  # noqa: E402
from PIL import Image, ImageFilter  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
J = os.path.join(AQUI, "..", "..", "Pokémon Ostinato") + "/"
T = 32
o = Image.open(os.path.join(AQUI, "teatro_nativo_original.png")).convert("RGB")
n = Image.open(os.path.join(AQUI, "teatro_nativo_pixellab.png")).convert("RGB")
A = np.asarray(o.filter(ImageFilter.GaussianBlur(4))).astype(float)
B = np.asarray(n.filter(ImageFilter.GaussianBlur(4))).astype(float)
final = Image.fromarray(np.clip(np.asarray(n).astype(float) + A - B, 0, 255).astype(np.uint8))
sys.path.insert(0, AQUI)
from motas import quita_motas  # noqa: E402
final, n_motas = quita_motas(final, D=24)                   # los puntitos sueltos de otro color
print("motas quitadas", n_motas)
final = final.resize((final.width * 2, final.height * 2), Image.NEAREST)

mapa = marshal.load_file(J + "Data/Map013.rxdata")
ruta = J + "Graphics/Tilesets/Teatro Bambalina.png"
hoja = Image.open(ruta).convert("RGBA")
D = mapa["data"]
uso = Counter(D[x, y, z] for x in range(D.xsize) for y in range(D.ysize) for z in range(3))
cambios = 0
for y in range(D.ysize):
    for x in range(D.xsize):
        for z in (0, 1, 2):
            t = D[x, y, z]
            if t < 384 or (z and uso[t] > 1):
                continue
            i = t - 384
            celda = final.crop((x * T, y * T, x * T + T, y * T + T)).convert("RGBA")
            celda.putalpha(hoja.crop(((i % 8) * T, (i // 8) * T, (i % 8) * T + T, (i // 8) * T + T)).getchannel("A"))
            hoja.paste(celda, ((i % 8) * T, (i // 8) * T))
            cambios += 1
print("tiles", cambios)
if "--escribir" in sys.argv:
    copia = os.path.join(AQUI, "copias", time.strftime("%Y%m%d_%H%M%S"))
    os.makedirs(copia, exist_ok=True)
    shutil.copy2(ruta, copia)
    hoja.save(ruta)
    print("escrito; copia en", copia)
