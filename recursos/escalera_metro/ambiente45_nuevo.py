# La oscuridad de la escalera del metro (mapa 45, ahora 33x14) para 029_TunelVivo: huecos de luz de los apliques de la pared, el neon de la discoteca, la luz
# de la calle bajando por la escalera de salida (arriba, x 15-18) y la escalera nueva (abajo a la derecha) a oscuras.
#   python3 ambiente45_nuevo.py <carpeta del juego> "<lista de apliques [(x, y), ...] en px>"
import ast
import os
import sys

import numpy as np
from PIL import Image

JUEGO, APLIQUES = sys.argv[1], ast.literal_eval(sys.argv[2])
W, H = 33 * 32, 14 * 32
yy, xx = np.mgrid[0:H, 0:W].astype(float)
luz = np.zeros((H, W))
for lx, ly in APLIQUES:
    luz = np.maximum(luz, 0.78 * np.exp(-((xx - lx) ** 2 + (yy - ly) ** 2) / (2 * 46.0 ** 2)))
luz = np.maximum(luz, 0.45 * np.exp(-((xx - 147) ** 2 + (yy - 113) ** 2) / (2 * 36.0 ** 2)))      # neon de la discoteca
luz = np.maximum(luz, 0.35 * np.exp(-((xx - 975) ** 2 + (yy - 106) ** 2) / (2 * 36.0 ** 2)))      # el cartel naranja del metro
luz = np.maximum(luz, 0.95 * np.exp(-((xx - 549) ** 2 / (2 * 70.0 ** 2) + (yy - 20) ** 2 / (2 * 140.0 ** 2))))   # la calle por la escalera
alfa = (205 * (1 - luz)).clip(16, 205).astype(np.uint8)
osc = np.zeros((H, W, 4), np.uint8)
osc[..., 0], osc[..., 1], osc[..., 2], osc[..., 3] = 6, 9, 20, alfa
Image.fromarray(osc, "RGBA").save(os.path.join(JUEGO, "Graphics", "Pictures", "Tunel", "oscuro_45.png"))
print("oscuro_45.png", W, H)
