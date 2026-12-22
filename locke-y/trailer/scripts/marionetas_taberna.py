"""Acto II, «nadie confía en él»: el héroe entra cabizbajo en la taberna, los tres parroquianos le miran y uno a uno
le niegan con el cuerpo y se apartan de él (sin girarse: girar una figura plana canta); se queda solo bajo un foco y funde a negro.

    python3 marionetas_taberna.py <carpeta imagenes> <salida.mp4> [--still t]
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from marionetas_comun import (W, H, recortar, fondo, pista, saltitos, poner, capa, sombra_suelo, oscurecer, video,
                              seg, ease)

IMG = Path(sys.argv[1]); SALIDA = Path(sys.argv[2])
STILL = float(sys.argv[sys.argv.index('--still') + 1]) if '--still' in sys.argv else None
DUR = 11.0
FLOOR = 962                      # mitad del suelo de madera de la taberna

FONDO = fondo(IMG / 'fondo_taberna_marionetas.png')
HEROE = recortar(IMG / 'ff_marioneta_heroe.png', 470)
TABERNERO = recortar(IMG / 'ff_marioneta_tabernero.png', 440)
GRANJERO = recortar(IMG / 'ff_marioneta_granjero.png', 450, espejo=True)   # Firefly lo dio mirando a la derecha
ALDEANA = recortar(IMG / 'ff_marioneta_aldeana.png', 400)

# los tres miran a la izquierda (hacia la puerta); darse la vuelta = sx a -1
PARROQUIANOS = [  # (figura, x, desfase de la respiración, momento en que se gira)
    (ALDEANA, 1010, 0.0, 4.9),
    (GRANJERO, 1290, 1.3, 5.7),
    (TABERNERO, 1560, 2.1, 6.5),
]

# héroe (mira a la derecha): entra arrastrando los pies, cabizbajo; se anima un momento; se viene abajo
H_CLAVES = [(0.6, -300, 0, -5), (3.6, 600, 0, -5),
            (4.1, 600, 0, -5), (4.45, 650, 0, 3), (4.8, 650, 0, 0),          # da un paso esperanzado
            (7.2, 650, 0, 0), (8.0, 610, 0, -11, 1.0, 0.97), (11, 610, 0, -11, 1.0, 0.97)]
H_SALTOS = [(0.6, 3.6, 8, 9), (4.1, 4.45, 1, 16)]


def fuego(c, t):
    """luz de la chimenea que parpadea sobre toda la escena"""
    k = 0.55 + 0.25 * np.sin(t * 7.3) + 0.15 * np.sin(t * 13.1 + 1) + 0.05 * np.sin(t * 29.7)
    ov = capa()
    ImageDraw.Draw(ov).ellipse([1300, 380, 2300, 1300], fill=(255, 140, 40, int(60 * k)))
    c.alpha_composite(ov.filter(ImageFilter.GaussianBlur(160)))


def foco(c, x, fuerza):
    """todo se oscurece menos un círculo de luz sobre el héroe"""
    if fuerza <= 0: return
    m = Image.new('L', (W, H), 0)
    ImageDraw.Draw(m).ellipse([x - 330, 330, x + 330, FLOOR + 110], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(90))
    sombra = Image.new('RGBA', (W, H), (10, 4, 0, 0))
    sombra.putalpha(Image.eval(m, lambda v: int((255 - v) * 0.82 * fuerza)))
    c.alpha_composite(sombra)


def fotograma(t):
    c = FONDO.copy()
    hx, hy, ha, hsx, hsy = pista(H_CLAVES, t)
    s, b = saltitos(H_SALTOS, t); hy += s; ha += b * 0.6
    sombra_suelo(c, hx, FLOOR, hy, 130)
    figs = []
    for fig, x, fase, t_giro in PARROQUIANOS:
        y = 2.5 * np.sin(t * 2.4 + fase)                                    # respiran
        ang = 0.0
        if 3.6 <= t < 4.0: y += abs(np.sin(np.pi * seg(t, 3.6, 4.0))) * 22   # se sobresaltan al verle entrar
        sx = 1.0
        if t_giro <= t < t_giro + 0.7:                                       # niega: se balancea de lado a lado
            ang = 5 * np.sin(2 * np.pi * 3 * (t - t_giro)) * (1 - seg(t, t_giro, t_giro + 0.7))
        if t >= t_giro + 0.7:                                                # salta hacia atrás y se aparta de él
            q = seg(t, t_giro + 0.7, t_giro + 1.05)
            x += 70 * ease(q)
            y += np.sin(np.pi * q) * 24
            ang = -7 * ease(q)
        sombra_suelo(c, x, FLOOR, y, 115)
        figs.append((fig, x, y, ang, sx))
    for fig, x, y, ang, sx in figs:
        poner(c, *fig, x, FLOOR - y, ang, sx, sombra_dx=14)
    poner(c, *HEROE, hx, FLOOR - hy, ha, hsx, hsy, sombra_dx=14)
    fuego(c, t)
    foco(c, hx - 20, ease(seg(t, 7.4, 9.0)))
    return oscurecer(c.convert('RGB'), min(1.0, t / 0.5) * (1 - seg(t, 10.0, 11.0)))


if STILL is not None:
    fotograma(STILL).save(SALIDA); print('guardado', SALIDA); sys.exit()
video(fotograma, DUR, SALIDA)
print('guardado', SALIDA)
