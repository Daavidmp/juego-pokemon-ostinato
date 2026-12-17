"""Monta la tira con los cuadros de la hoja de Firefly TAL COMO ESTAN (sin recuperar la rejilla, sin reducir la paleta, sin remuestrear): cada cuadro se recorta de la hoja a su tamano, el fondo blanco
exterior se quita (relleno desde el borde, umbral 238) y se alinean por la dama (abajo a la derecha). Asi conservan la calidad que se ve en la hoja.
  python3 tira_original.py <hoja.png> <salida> [--mitad]   (--mitad: ademas una version a la mitad, reduccion exacta 2:1)"""
import os
import sys
from collections import deque

import numpy as np
from PIL import Image

HOJA, SAL = sys.argv[1], sys.argv[2]
os.makedirs(os.path.join(SAL, "frames"), exist_ok=True)
im = Image.open(HOJA).convert("RGB")
CEL = [(0, 0, 700, 387), (700, 0, 1376, 387), (0, 388, 691, 768), (691, 388, 1376, 768)]


def sin_fondo(c):
    a = np.array(c).astype(int); h, w = a.shape[:2]
    bl = a.min(2) >= 238
    fuera = np.zeros((h, w), bool); q = deque()
    for x in range(w):
        for y in (0, h - 1):
            if bl[y, x] and not fuera[y, x]:
                fuera[y, x] = True; q.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if bl[y, x] and not fuera[y, x]:
                fuera[y, x] = True; q.append((y, x))
    while q:
        y, x = q.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            yy, xx = y + dy, x + dx
            if 0 <= yy < h and 0 <= xx < w and bl[yy, xx] and not fuera[yy, xx]:
                fuera[yy, xx] = True; q.append((yy, xx))
    rgba = np.dstack([a.astype(np.uint8), np.where(fuera, 0, 255).astype(np.uint8)])
    r = Image.fromarray(rgba, "RGBA")
    return r.crop(r.getbbox())


cuadros = [sin_fondo(im.crop(b)) for b in CEL]
print([c.size for c in cuadros])
CW, CH = max(c.width for c in cuadros) + 16, max(c.height for c in cuadros) + 16
lienzos = []
for c in cuadros:
    L = Image.new("RGBA", (CW, CH), (0, 0, 0, 0)); L.alpha_composite(c, (CW - 8 - c.width, CH - 8 - c.height)); lienzos.append(L)
# orden de apertura: 0 media, 3 media (cerrando), 1 mas abierta, 2 muy abierta
poses = [lienzos[0], lienzos[3], lienzos[1], lienzos[2]]
orden = [0, 0, 1, 1, 2, 2, 3, 3, 3, 2, 2, 1, 1, 0, 0, 0]


def montar(escala, nombre):
    CWe, CHe = CW // escala, CH // escala
    lado = max(CWe, CHe)
    tira = Image.new("RGBA", (lado * 16, lado), (0, 0, 0, 0))
    for i, o in enumerate(orden):
        p = poses[o]
        if escala > 1:
            p = p.resize((CWe, CHe), Image.BOX)
        c = Image.new("RGBA", (lado, lado), (0, 0, 0, 0)); c.alpha_composite(p, ((lado - CWe) // 2, lado - CHe))
        c.save(os.path.join(SAL, "frames", "%s_%d.png" % (nombre, i)))
        tira.alpha_composite(c, (i * lado, 0))
    tira.save(os.path.join(SAL, "tira_%s_%d.png" % (nombre, lado)))
    print(nombre, "cuadro", lado, "tira", tira.size)


montar(1, "original")
if "--mitad" in sys.argv:
    montar(2, "mitad")
