"""Acto VI, «las dos puertas»: el héroe entra en el patio y se para entre la puerta grande (izquierda, dorada) y la
enfermería (derecha). Mira la puerta grande y la luz crece; duda y retrocede hacia la enfermería mientras la farolilla
parpadea; se recompone y entra en la luz. Destello dorado y funde a negro (sin título).
El héroe mira siempre a la izquierda, hacia la puerta grande: no hay que darle la vuelta.

    python3 marionetas_puertas.py <carpeta imagenes> <salida.mp4> [--still t]
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from marionetas_comun import (W, H, recortar, fondo, poner, capa, sombra_suelo, oscurecer, video, seg, ease)

IMG = Path(sys.argv[1]); SALIDA = Path(sys.argv[2])
STILL = float(sys.argv[sys.argv.index('--still') + 1]) if '--still' in sys.argv else None
DUR = 11.8
FLOOR = 918                       # adoquines del patio
PUERTA = (410, 600)               # la rendija de luz entre las dos hojas de la puerta grande
FAROL = (1455, 640)

FONDO = fondo(IMG / 'fondo_puertas_marionetas.png')
HEROE = recortar(IMG / 'ff_marioneta_heroe.png', 450, espejo=True)   # mira a la izquierda, a la puerta grande


def brillo(c, x, y, r, a, color, ry=None):
    if a <= 0: return
    ry = ry or r
    ov = capa()
    ImageDraw.Draw(ov).ellipse([x - r, y - ry, x + r, y + ry], fill=color + (int(min(255, a)),))
    c.alpha_composite(ov.filter(ImageFilter.GaussianBlur(min(r, ry) * 0.5)))


def rayos(c, a):
    """haces de luz que salen de la puerta grande hacia el suelo"""
    if a <= 0: return
    ov = capa(); d = ImageDraw.Draw(ov)
    x, y = PUERTA
    for dx in (-160, -40, 90, 240, 420):
        d.polygon([(x - 12, y - 200), (x + 12, y - 200), (x + dx + 90, FLOOR + 40), (x + dx - 30, FLOOR + 40)],
                  fill=(255, 220, 140, int(a * 0.35)))
    c.alpha_composite(ov.filter(ImageFilter.GaussianBlur(28)))


def heroe(t):
    """(x, alto, ang, escala, alfa)"""
    x, alto, ang = 2150.0, 0.0, 0.0
    p = seg(t, 0.5, 3.0)                                                # entra por la derecha
    x = 2150 - (2150 - 1010) * ease(p)
    alto = abs(np.sin(np.pi * 7 * p)) * 15 * (0 < p < 1); ang = -3 * np.sin(np.pi * 7 * p) * (0 < p < 1)
    ang += 6 * ease(seg(t, 3.2, 3.7)) * (1 - ease(seg(t, 4.3, 4.6)))     # mira la puerta grande
    q = ease(seg(t, 4.5, 5.4))                                          # duda: retrocede hacia la enfermería
    x += 110 * q * (1 - ease(seg(t, 5.9, 6.4)))
    ang -= 5 * q * (1 - ease(seg(t, 5.9, 6.4)))
    if 4.5 <= t < 5.9: x += 3 * np.sin(t * 70)                         # tiembla
    alto += abs(np.sin(np.pi * seg(t, 5.9, 6.3))) * 34                  # se recompone de un saltito
    p2 = seg(t, 6.5, 8.8)                                               # va hacia la puerta grande
    x -= (1010 - 560) * ease(p2)
    alto += abs(np.sin(np.pi * 6 * p2)) * 15 * (0 < p2 < 1); ang += 3 * np.sin(np.pi * 6 * p2) * (0 < p2 < 1)
    p3 = seg(t, 8.8, 9.8)                                               # entra en la luz: se aleja y se desvanece
    x -= 140 * ease(p3)
    alto += 34 * ease(p3)
    return x, alto, ang, 1 - 0.22 * ease(p3), 1 - ease(seg(t, 9.2, 9.8))


def fotograma(t):
    c = FONDO.copy()
    # la puerta grande: la luz late y crece cuando la mira, y se desborda cuando entra
    luz = 0.55 + 0.1 * np.sin(t * 2.1) + 0.35 * ease(seg(t, 3.2, 3.8)) * (1 - 0.6 * ease(seg(t, 4.5, 5.2))) \
        + 0.5 * ease(seg(t, 6.3, 8.8)) + 2.0 * ease(seg(t, 8.8, 10.0))
    rayos(c, 255 * min(1.2, luz * 0.7))
    brillo(c, PUERTA[0], PUERTA[1], 120 + 60 * luz, 110 * luz, (255, 200, 110), 300 + 60 * luz)
    # la farolilla de la enfermería: parpadea, sobre todo cuando él duda
    k = 0.6 + 0.2 * np.sin(t * 9.1) + 0.2 * np.sin(t * 23.7) * (1 + 1.5 * (4.5 <= t < 5.9))
    brillo(c, *FAROL, 60, 90 * max(0, k), (255, 170, 70))
    x, alto, ang, esc, alfa = heroe(t)
    if alfa > 0:
        spr, pie = HEROE
        if alfa < 1:
            spr = spr.copy(); spr.putalpha(spr.getchannel('A').point(lambda v: int(v * alfa)))
        sombra_suelo(c, x, FLOOR - 34 * (1 - esc) / 0.22, alto, 125 * esc)
        poner(c, spr, pie, x, FLOOR - alto, ang, esc, esc, sombra=alfa > 0.5, sombra_dx=14)
    # destello dorado que lo llena todo; luego funde a negro
    blanco = ease(seg(t, 9.3, 10.0))
    if blanco > 0:
        c.alpha_composite(Image.new('RGBA', (W, H), (255, 236, 190, int(255 * blanco))))
    return oscurecer(c.convert('RGB'), min(1.0, t / 0.5) * (1 - seg(t, DUR - 1.2, DUR)))


if STILL is not None:
    fotograma(STILL).save(SALIDA); print('guardado', SALIDA); sys.exit()
video(fotograma, DUR, SALIDA)
print('guardado', SALIDA)
