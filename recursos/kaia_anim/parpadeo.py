"""Hojas del parpadeo de Kaia, a mano a partir de la de andar del juego (kaia.png). Solo cambia la columna 0 (el quieto):
Kaia parpadea parada (los cuadros de perfil de PixelLab al andar no tienen el parpado azul para cerrarlos).
  <hoja>_parp2.png  ojos cerrados (el ojo se rellena de piel y queda una raya oscura bajo el parpado)
Cada ojo se busca por su parpado azul (#55bbe6 y parecidos); la fila de espaldas no tiene ojos y no cambia.
El plugin 045_Parpadeo.rb las pone un momento cada pocos segundos, al azar.

  python3 parpadeo.py [--escribir]
"""
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from PIL import Image

AQUI = Path(__file__).resolve().parent
CHARS = AQUI.parent.parent / 'Pokémon Ostinato' / 'Graphics' / 'Characters'
RAYA = (0x75, 0x02, 0x49, 255)


def azul(p):
    return p[3] > 0 and p[2] > 180 and p[0] < 150 and p[1] > 130


def de_ojo(p):
    """Blanco, grises y negro: lo que hay dentro del ojo."""
    r, g, b = (int(v) for v in p[:3])
    return p[3] > 0 and max(r, g, b) - min(r, g, b) < 30


def parpados(c):
    """Las cajas (x0, y0, x1, y1) de los parpados azules de una celda."""
    vistos, cajas = set(), []
    h, w = c.shape[:2]
    for y in range(h):
        for x in range(w):
            if (x, y) in vistos or not azul(c[y, x]):
                continue
            pila, comp = [(x, y)], []
            vistos.add((x, y))
            while pila:
                px, py = pila.pop()
                comp.append((px, py))
                for nx, ny in ((px + 1, py), (px - 1, py), (px, py + 1), (px, py - 1)):
                    if 0 <= nx < w and 0 <= ny < h and (nx, ny) not in vistos and azul(c[ny, nx]):
                        vistos.add((nx, ny))
                        pila.append((nx, ny))
            if len(comp) >= 3:
                xs, ys = [p[0] for p in comp], [p[1] for p in comp]
                cajas.append((min(xs), min(ys), max(xs), max(ys)))
    return cajas


def piel(c):
    cuenta = Counter(tuple(p) for p in c.reshape(-1, 4) if p[3] and p[0] > 235 and p[1] > 200 and p[2] > 185 and p[0] - p[2] > 12)
    return np.array(cuenta.most_common(1)[0][0]) if cuenta else np.array([0xfd, 0xe8, 0xdb, 255])


def celda(c, paso):
    c = c.copy()
    sk = piel(c)
    for x0, y0, x1, y1 in parpados(c):
        tapa = c[y1, x0]
        for y in range(y1 + 1, min(y1 + 7, 64)):
            for x in range(max(x0 - 2, 0), min(x1 + 3, 64)):
                if not de_ojo(c[y, x]):
                    continue
                if paso == 1:
                    if y <= y1 + 2 and x0 <= x <= x1:
                        c[y, x] = tapa
                else:
                    c[y, x] = sk
        if paso == 2:
            for y in (y1 + 1, y1 + 2):
                for x in range(x0, x1 + 1):
                    if y < 64:
                        c[y, x] = RAYA
    return c


def hoja(nombre, paso):
    a = np.array(Image.open(AQUI / f'{nombre}.png').convert('RGBA'))
    for r in range(a.shape[0] // 64):
        a[r * 64:r * 64 + 64, 0:64] = celda(a[r * 64:r * 64 + 64, 0:64], paso)
    return Image.fromarray(a)


if __name__ == '__main__':
    for nombre in ('kaia',):
        for paso in (2,):                   # el medio cierre (1) parecia abrir mas los ojos: no se usa
            im = hoja(nombre, paso)
            im.save(AQUI / f'{nombre}_parp{paso}.png')
            if '--escribir' in sys.argv:
                im.save(CHARS / f'{nombre}_parp{paso}.png')
