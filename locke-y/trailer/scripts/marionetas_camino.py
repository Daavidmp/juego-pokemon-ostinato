"""Acto IV, «los 8 obstáculos»: los 8 estandartes de los gimnasios de Espada, plantados con su palo en el suelo de
primer plano (más cerca que el héroe y más grandes), pasan de derecha a izquierda por delante del héroe, que anda en el centro por detrás (la cámara le sigue). Cuando cada
uno le pasa por delante se mece y aparece su level cap bordado en dorado en la tela.

    python3 marionetas_camino.py <carpeta imagenes> <salida.mp4> [--still t]
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from marionetas_comun import (W, H, recortar, fondo, poner, capa, sombra_suelo, oscurecer, video, seg, ease)

IMG = Path(sys.argv[1]); SALIDA = Path(sys.argv[2])
STILL = float(sys.argv[sys.argv.index('--still') + 1]) if '--still' in sys.argv else None
FLOOR = 960                       # mitad del camino de tierra
FUENTE = '/mnt/c/Windows/Fonts/georgiab.ttf'
DUR = 14.5
HX = W / 2                        # el héroe anda en el sitio, en el centro
SUELO_DELANTE = 1072              # pie de los palos: más abajo que el héroe = más cerca de la cámara
ALTO_EST = 720                   # alto de cada estandarte, del pie del palo a la punta
SEP = 640                         # separación entre estandartes
V = 470                           # velocidad a la que pasan (px/s)
X_INICIO = W + 260                # el primero entra por la derecha

# los 8 gimnasios de Espada con su level cap (app/espada.py)
GIMNASIOS = [('planta', 24), ('agua', 29), ('fuego', 32), ('lucha', 43),
             ('hada', 46), ('roca', 50), ('siniestro', 55), ('dragon', 58)]

FONDO = fondo(IMG / 'fondo_camino_marionetas.png')
HEROE = recortar(IMG / 'ff_marioneta_heroe.png', 440)


def plantado(nombre):
    """el estandarte entero, con su palo. -> (RGBA, pie del palo, centro de la barra)"""
    im, pie = recortar(IMG / f'ff_estandarte_{nombre}.png', ALTO_EST, distancia=True)
    al = np.asarray(im)[..., 3] > 128
    anchos = al.sum(1)
    barra = np.flatnonzero(anchos > anchos.max() * 0.45)[0]          # la barra: la primera fila ancha
    cols = np.flatnonzero(al[barra + 30:barra + 200].any(0))          # la tela, bajo la barra
    return im, pie, ((cols.min() + cols.max()) / 2, barra + 4)


ESTANDARTES = [plantado(n) for n, _ in GIMNASIOS]


def x_estandarte(i, t):
    return X_INICIO + i * SEP - V * t


def paso(i):
    """momento en que el estandarte i pasa por delante del héroe"""
    return (X_INICIO + i * SEP - HX) / V


def bordado(spr, piv, s):
    """capa del tamaño del estandarte con el nivel bordado en dorado en la parte alta de la tela (bajo la barra,
    encima del emblema), para que se mezca con ella"""
    ov = Image.new('RGBA', spr.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    f = ImageFont.truetype(FUENTE, 34)
    w = d.textlength(s, font=f)
    d.text((piv[0] - w / 2, piv[1] + 26), s, font=f, fill=(236, 196, 98, 255), stroke_width=3, stroke_fill=(52, 30, 8, 255))
    m = Image.fromarray(np.minimum(np.asarray(ov.getchannel('A')), np.asarray(spr.getchannel('A'))))   # solo sobre la tela
    ov.putalpha(m)
    return ov


BORDADOS = [bordado(spr, barra, f'NV. {cap}') for (_, cap), (spr, pie, barra) in zip(GIMNASIOS, ESTANDARTES)]


def fotograma(t):
    c = FONDO.copy()
    # el héroe, por detrás, a saltitos
    fase = V * t / 150
    alto = abs(np.sin(np.pi * fase)) * 16
    ang = 3 * np.sin(np.pi * fase)
    sombra_suelo(c, HX, FLOOR, alto, 125)
    poner(c, *HEROE, HX, FLOOR - alto, ang, sombra_dx=16)
    # los estandartes, delante, colgando
    for i, ((nombre, cap), (spr, pie, barra)) in enumerate(zip(GIMNASIOS, ESTANDARTES)):
        u = t - paso(i) + 0.15
        ang = 0.5 * np.sin(t * 1.3 + i * 1.7)                           # brisa
        if u > 0: ang += 2.5 * np.exp(-u * 1.6) * np.sin(u * 7)        # se mece al pasar él (desde el pie del palo)
        x = x_estandarte(i, t)
        if not -500 < x < W + 500: continue
        sombra_suelo(c, x, SUELO_DELANTE - 4, 0, 90)
        poner(c, spr, pie, x, SUELO_DELANTE, ang, sombra_dx=26)
        if u > 0:                                                       # su nivel aparece bordado y se queda
            q = seg(u, 0, 0.3)
            b = BORDADOS[i] if q >= 1 else BORDADOS[i].copy()
            if q < 1: b.putalpha(b.getchannel('A').point(lambda v: int(v * q)))
            poner(c, b, pie, x, SUELO_DELANTE, ang, sombra=False)
    return oscurecer(c.convert('RGB'), min(1.0, t / 0.5) * (1 - seg(t, DUR - 1.0, DUR)))


if STILL is not None:
    fotograma(STILL).save(SALIDA); print('guardado', SALIDA); sys.exit()
video(fotograma, DUR, SALIDA)
print('guardado', SALIDA)
