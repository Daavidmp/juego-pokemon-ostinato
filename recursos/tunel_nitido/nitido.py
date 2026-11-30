"""Mapas troceados en nitido (tunel 15-18, teatro 13): cada mapa, dibujado desde sus .rxdata, se pasa por PixelLab
image_to_pixelart (fiel, fuerza 200; 6 trozos por mapa, entrada x3 LANCZOS, salida al tamaño real) y se le devuelve
el color de antes (lo de baja frecuencia: nuevo + desenfoque(viejo, 3) - desenfoque(nuevo, 3)), porque PixelLab
apaga los colores y el brillo de las lamparas.
   python3 nitido.py <carpeta con t15.png.. y trozos/N_K.png (PixelLab) y trozos/cajas.txt> <salida previas> [--escribir]
Los mapas son una imagen troceada (un tile por casilla, capa 0, sin tiles repetidos), asi que solo cambian los
pixeles de cada tile en su hoja: paso, prioridad y eventos no se tocan.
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

DIR, SAL = sys.argv[1], sys.argv[2]
AQUI = os.path.dirname(os.path.abspath(__file__))
J = os.path.join(AQUI, "..", "..", "Pokémon Ostinato") + "/"
T, R = 32, 3
os.makedirs(SAL, exist_ok=True)
cajas = {}
for linea in open(os.path.join(DIR, "trozos", "cajas.txt")):
    n, k, x, y, w, h = map(int, linea.split())
    cajas.setdefault(n, []).append((k, x, y, w, h))

hojas, cambios = {}, {}
for n, lista in sorted(cajas.items()):
    viejo = Image.open(os.path.join(DIR, f"t{n}.png")).convert("RGB")
    nuevo = viejo.copy()
    for k, x, y, w, h in lista:
        px = Image.open(os.path.join(DIR, "trozos", f"{n}_{k}.png_px.png")).convert("RGB")
        assert px.size == (w, h), (n, k, px.size)
        nuevo.paste(px, (x, y))
    A = np.asarray(viejo.filter(ImageFilter.GaussianBlur(R))).astype(float)
    B = np.asarray(nuevo.filter(ImageFilter.GaussianBlur(R))).astype(float)
    final = Image.fromarray(np.clip(np.asarray(nuevo).astype(float) + A - B, 0, 255).astype(np.uint8))
    final.save(os.path.join(SAL, f"t{n}_nitido.png"))
    mapa = marshal.load_file(J + "Data/Map%03d.rxdata" % n)
    ts = marshal.load_file(J + "Data/Tilesets.rxdata")[mapa["tileset_id"]]
    nombre = ts["tileset_name"]
    nombre = nombre.decode() if isinstance(nombre, bytes) else str(getattr(nombre, "value", nombre))
    if isinstance(nombre, bytes):
        nombre = nombre.decode()
    ruta = J + "Graphics/Tilesets/" + nombre + ".png"
    if ruta not in hojas:
        hojas[ruta] = Image.open(ruta).convert("RGBA")
    hoja = hojas[ruta]
    D = mapa["data"]
    uso = Counter(D[xx, yy, z] for xx in range(D.xsize) for yy in range(D.ysize) for z in range(3))
    for yy in range(D.ysize):
        for xx in range(D.xsize):
            for z in (0, 1, 2):                   # capas 1-2 (lo que tapa a Kaia): mismo dibujo, su forma de antes
                t = D[xx, yy, z]
                if t < 384 or (z and uso[t] > 1):
                    continue
                i = t - 384
                celda = final.crop((xx * T, yy * T, xx * T + T, yy * T + T)).convert("RGBA")
                celda.putalpha(hoja.crop(((i % 8) * T, (i // 8) * T, (i % 8) * T + T, (i // 8) * T + T)).getchannel("A"))
                hoja.paste(celda, ((i % 8) * T, (i // 8) * T))
                cambios[ruta] = cambios.get(ruta, 0) + 1
print({os.path.basename(k): v for k, v in cambios.items()})
if "--escribir" in sys.argv:
    copia = os.path.join(AQUI, "copias", time.strftime("%Y%m%d_%H%M%S"))
    os.makedirs(copia, exist_ok=True)
    for ruta, hoja in hojas.items():
        shutil.copy2(ruta, copia)
        hoja.save(ruta)
    print("escrito; copia en", copia)
