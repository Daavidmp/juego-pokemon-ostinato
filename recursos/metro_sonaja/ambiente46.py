"""La oscuridad del Metro Sonaja (mapa 46, 40x14) para 029_TunelVivo (la misma luz del tunel): oscuro_46.png con huecos de luz en los 3 apliques,
el neon de la discoteca, el cartel naranja, la boca de la escalera (luz de arriba, cae hasta el suelo) y el borde del anden, que se deja mas claro
para que se vea el tren (va por encima de la oscuridad) y las luces de entrada. Los dos tuneles de los lados y la via, en penumbra.
  python3 ambiente46.py <carpeta del juego> "<apliques [(x, y), ...]>"
"""
import ast
import os
import sys

import numpy as np
from PIL import Image

JUEGO, APLIQUES = sys.argv[1], ast.literal_eval(sys.argv[2])
W, H = 40 * 32, 14 * 32
yy, xx = np.mgrid[0:H, 0:W].astype(float)


def foco(cx, cy, sx, sy, f):
    return f * np.exp(-(((xx - cx) ** 2) / (2 * sx ** 2) + ((yy - cy) ** 2) / (2 * sy ** 2)))


luz = np.zeros((H, W))
for lx, ly in APLIQUES:
    luz = np.maximum(luz, foco(lx, ly, 52, 46, 0.80))              # el halo de la pared
    luz = np.maximum(luz, foco(lx, ly + 105, 80, 85, 0.55))        # y el charco de luz del suelo debajo
luz = np.maximum(luz, foco(265, 130, 34, 34, 0.45))                # neon de la discoteca
luz = np.maximum(luz, foco(1060, 135, 56, 34, 0.40))               # el cartel naranja nuevo
luz = np.maximum(luz, foco(683, 120, 62, 100, 0.95))               # la luz de la escalera
luz = np.maximum(luz, foco(683, 250, 70, 80, 0.45))                # cayendo al suelo
luz = np.maximum(luz, foco(640, 328, 560, 36, 0.50))               # el borde del anden: se ve el tren y las luces de entrada
luz = np.maximum(luz, foco(640, 390, 520, 40, 0.30))               # y la via bajo el tren
alfa = (205 * (1 - luz)).clip(16, 205)
alfa[:, :128] = np.maximum(alfa[:, :128], 175)                     # los dos tuneles de los lados, mas oscuros
alfa[:, 1150:] = np.maximum(alfa[:, 1150:], 175)
osc = np.zeros((H, W, 4), np.uint8)
osc[..., 0], osc[..., 1], osc[..., 2], osc[..., 3] = 6, 9, 20, alfa.astype(np.uint8)
Image.fromarray(osc, "RGBA").save(os.path.join(JUEGO, "Graphics", "Pictures", "Tunel", "oscuro_46.png"))
print("oscuro_46.png", W, H)
