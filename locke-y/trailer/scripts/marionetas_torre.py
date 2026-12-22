"""Acto V, «la torre»: noche de tormenta; el héroe llega por el camino hasta la torre. Un relámpago y el rival aparece
en la azotea, tras el parapeto (asoma entre las almenas), con la espada en alto y unos saltitos de chulería.
El héroe mira arriba y se inclina hacia delante, decidido; la cámara se acerca y funde a negro.

    python3 marionetas_torre.py <carpeta imagenes> <salida.mp4> [--still t]
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter
from marionetas_comun import (W, H, recortar, fondo, poner, capa, sombra_suelo, oscurecer, video, seg, ease)

IMG = Path(sys.argv[1]); SALIDA = Path(sys.argv[2])
STILL = float(sys.argv[sys.argv.index('--still') + 1]) if '--still' in sys.argv else None
DUR = 10.5
FLOOR = 962                       # franja de tierra de delante
HX_FIN = 560                      # donde se para el héroe
RX, R_PIES = 1606, 280            # el rival en la azotea: pies escondidos tras el muro del parapeto
RAYOS = [3.4, 6.1]

FONDO = fondo(IMG / 'fondo_torre_marionetas.png')


def noche(fig):
    """la marioneta con luz de luna: más oscura y azulada"""
    spr, pie = fig
    rgb = ImageChops.multiply(spr.convert('RGB'), Image.new('RGB', spr.size, (150, 155, 205)))
    out = rgb.convert('RGBA'); out.putalpha(spr.getchannel('A'))
    return out, pie


HEROE = noche(recortar(IMG / 'ff_marioneta_heroe.png', 440))
RIVAL = noche(recortar(IMG / 'ff_marioneta_rival.png', 270, espejo=True))   # mira a la izquierda, hacia el héroe

# lo que tapa al rival: el muro del parapeto y las almenas de delante (medido sobre el fondo a 1920x1080)
_m = Image.new('L', (W, H), 0); _d = ImageDraw.Draw(_m)
_d.rectangle([1355, 190, 1775, 300], fill=255)
for x0, x1, y0 in ((1362, 1422, 132), (1530, 1590, 145), (1623, 1682, 145), (1710, 1770, 132)):
    _d.rectangle([x0, y0, x1, 190], fill=255)
PARAPETO = FONDO.copy(); PARAPETO.putalpha(_m.filter(ImageFilter.GaussianBlur(1)))
VENTANAS = [(1462, 401), (1579, 401), (1694, 401)]


def lluvia(c, t):
    ov = capa(); d = ImageDraw.Draw(ov)
    rng = np.random.default_rng(int(t * 24))
    for _ in range(260):
        x, y = rng.uniform(-200, W), rng.uniform(-100, H)
        L = rng.uniform(22, 46)
        d.line([x, y, x + L * 0.35, y + L], fill=(190, 200, 235, int(rng.uniform(35, 85))), width=2)
    c.alpha_composite(ov)


def rayo(c, t, t0):
    """relámpago: dos destellos seguidos; el trazo baja quebrado por el cielo de la izquierda"""
    u = t - t0
    if not 0 <= u < 0.45: return 0.0
    f = 1.0 if u < 0.08 else (0.4 if u < 0.16 else (0.9 if u < 0.22 else max(0, 1 - (u - 0.22) / 0.23)))
    rng = np.random.default_rng(int(t0 * 10))
    pts = [(rng.uniform(250, 600), 0)]
    while pts[-1][1] < 560:
        x, y = pts[-1]
        pts.append((x + rng.uniform(-55, 55), y + rng.uniform(40, 80)))
    ov = capa(); d = ImageDraw.Draw(ov)
    d.line(pts, fill=(200, 190, 255, int(160 * f)), width=14)
    d.line(pts, fill=(255, 255, 255, int(255 * f)), width=4)
    c.alpha_composite(ov.filter(ImageFilter.GaussianBlur(2)))
    return f


def brillo(c, x, y, r, a, color):
    if a <= 0: return
    ov = capa()
    ImageDraw.Draw(ov).ellipse([x - r, y - r, x + r, y + r], fill=color + (int(a),))
    c.alpha_composite(ov.filter(ImageFilter.GaussianBlur(r * 0.5)))


def fotograma(t):
    c = FONDO.copy()
    destello = max(rayo(c, t, t0) for t0 in RAYOS)
    for x, y in VENTANAS:                                              # ventanas rojas que laten
        brillo(c, x, y, 34, 70 + 40 * np.sin(t * 2.3) + 90 * destello, (255, 40, 30))
    # el rival: sube tras el parapeto con el primer rayo; luego dos saltitos de chulería
    if t >= RAYOS[0]:
        sube = 1 - ease(seg(t, RAYOS[0], RAYOS[0] + 0.4))
        salto = abs(np.sin(np.pi * 2 * seg(t, 4.1, 4.9))) * 22 * (4.1 <= t < 4.9)
        ang = -3 * np.sin(np.pi * 2 * seg(t, 4.1, 4.9)) * (4.1 <= t < 4.9)
        poner(c, *RIVAL, RX, R_PIES + 230 * sube - salto, ang, sombra=False)
        c.alpha_composite(PARAPETO)
    lluvia(c, t)
    # el héroe: llega a saltitos, mira arriba, y se inclina hacia delante, decidido
    p = seg(t, 0.6, 3.2)
    hx = -260 + (HX_FIN + 260) * ease(p) + 60 * ease(seg(t, 6.2, 6.8))
    alto = abs(np.sin(np.pi * 7 * p)) * 14 * (0 < p < 1) + abs(np.sin(np.pi * seg(t, 6.2, 6.8))) * 18
    ang = 3 * np.sin(np.pi * 7 * p) * (0 < p < 1)
    ang += 9 * ease(seg(t, 5.0, 5.6)) * (1 - ease(seg(t, 6.1, 6.4)))     # mira arriba
    ang -= 9 * ease(seg(t, 6.1, 6.4))                                   # decidido
    sombra_suelo(c, hx, FLOOR, alto, 130)
    poner(c, *HEROE, hx, FLOOR - alto, ang, sombra_dx=16)
    if destello:                                                        # el cielo se enciende con el rayo
        c.alpha_composite(Image.new('RGBA', (W, H), (200, 200, 255, int(90 * destello))))
    z = 1 + 0.07 * ease(seg(t, 6.8, 9.8))                               # la cámara se acerca
    if z > 1:
        cx, cy = 1100, 560
        c = c.transform((W, H), Image.AFFINE, (1 / z, 0, cx - cx / z, 0, 1 / z, cy - cy / z), Image.BICUBIC)
    return oscurecer(c.convert('RGB'), min(1.0, t / 0.6) * (1 - seg(t, DUR - 1.0, DUR)))


if STILL is not None:
    fotograma(STILL).save(SALIDA); print('guardado', SALIDA); sys.exit()
video(fotograma, DUR, SALIDA)
print('guardado', SALIDA)
