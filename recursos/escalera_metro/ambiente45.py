# La oscuridad de la escalera del metro (mapa 45) para 029_TunelVivo, como la del túnel (ambiente18.py):
# oscuro_45.png con los huecos de luz de los tres apliques del rellano, el neón de la discoteca, y la luz de la calle
# que baja por la escalera de salida a Sonaja (arriba a la derecha). La escalera que baja al túnel queda a oscuras.
#   python3 ambiente45.py <carpeta del juego>
import os
import sys

import numpy as np
from PIL import Image

JUEGO = sys.argv[1]
T = os.path.join(JUEGO, "Graphics", "Pictures", "Tunel")
W, H = 25 * 32, 14 * 32
yy, xx = np.mgrid[0:H, 0:W].astype(float)
luz = np.zeros((H, W))
APLIQUES = [(145, 145), (305, 145), (463, 145)]          # los mismos sitios que LAMPARAS de 45 en el plugin
for lx, ly in APLIQUES:
    luz = np.maximum(luz, 0.78 * np.exp(-((xx - lx) ** 2 + (yy - ly) ** 2) / (2 * 46.0 ** 2)))
# el neón de la discoteca (un poco de luz, sin ser lámpara)
luz = np.maximum(luz, 0.45 * np.exp(-((xx - 225) ** 2 + (yy - 158) ** 2) / (2 * 36.0 ** 2)))
# la luz de la calle bajando por la escalera de salida (x 512-640), más fuerte arriba
luz = np.maximum(luz, 0.95 * np.exp(-((xx - 576) ** 2 / (2 * 70.0 ** 2) + (yy - 20) ** 2 / (2 * 140.0 ** 2))))
alfa = (205 * (1 - luz)).clip(16, 205).astype(np.uint8)
osc = np.zeros((H, W, 4), np.uint8)
osc[..., 0], osc[..., 1], osc[..., 2], osc[..., 3] = 6, 9, 20, alfa
Image.fromarray(osc, "RGBA").save(os.path.join(T, "oscuro_45.png"))
print("oscuro_45.png", W, H)
