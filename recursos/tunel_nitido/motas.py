"""Quita los puntitos de otro color de una imagen de pixel art (a su tamaño real), sin tocar la paleta.
Dos colores son 'iguales' si se alejan <= D (suma de |dR|+|dG|+|dB|). Un pixel con como mucho 1 vecino igual (de 8),
rodeado por >= 5 vecinos iguales entre si (iguales a su mediana) y distinto de ellos, toma el color de ese vecino que
mas se parece a la mediana (un color que ya esta en el dibujo, no una mezcla). Las lineas de 1 px sobreviven: tienen
2 vecinos iguales a lo largo de la linea. Se repite hasta que no quede ninguno."""
import numpy as np
from PIL import Image


def quita_motas(img, D=30, pasadas=6):
    a = np.asarray(img.convert("RGB")).astype(np.int32)
    H, W = a.shape[:2]
    total = 0
    for _ in range(pasadas):
        p = np.pad(a, ((1, 1), (1, 1), (0, 0)), mode="edge")
        vec = np.stack([p[1 + dy:1 + dy + H, 1 + dx:1 + dx + W]
                        for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dy or dx])          # 8,H,W,3
        iguales = (np.abs(vec - a).sum(3) <= D).sum(0)
        med = np.median(vec, axis=0)
        dmed = np.abs(vec - med).sum(3)
        rodeado = (dmed <= D).sum(0) >= 5
        distinto = np.abs(a - med).sum(2) > D
        mota = (iguales <= 1) & rodeado & distinto
        n = int(mota.sum())
        if not n:
            break
        total += n
        elegido = np.take_along_axis(vec, dmed.argmin(0)[None, ..., None], 0)[0]
        a = np.where(mota[..., None], elegido, a)
    return Image.fromarray(a.astype(np.uint8)), total
