"""Acto III, «la forja»: el herrero da unos martillazos a una espada al rojo sobre el yunque, cada vez más rápido, y un golpe final;
el héroe, que lo mira, se yergue. (Sin cartela «25 VIDAS»: se quitó.) (Los corazones que volaban a la pared se quitaron: quedaban raros.)
El martillazo es animación por sustitución (stop-motion): dos poses de Firefly del mismo muñeco, martillo arriba
(ff_marioneta_herrero) y martillo abajo (ff_marioneta_herrero_golpe), con una estela en la bajada.

    python3 marionetas_forja.py <carpeta imagenes> <salida.mp4> [--still t]
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
from marionetas_comun import (W, H, recortar, fondo, saltitos, poner, capa, sombra_suelo, oscurecer, video, seg, ease)

IMG = Path(sys.argv[1]); SALIDA = Path(sys.argv[2])
STILL = float(sys.argv[sys.argv.index('--still') + 1]) if '--still' in sys.argv else None
DUR = 8.6
FLOOR = 905                       # suelo de tierra de la herrería
FUENTE = '/mnt/c/Windows/Fonts/georgiab.ttf'
HX = 600                          # pies del herrero
HEROE_X = 1430

FONDO = fondo(IMG / 'fondo_forja_marionetas.png')
_alto_crudo = recortar(IMG / 'ff_marioneta_herrero.png', 0, escala=1.0)[0].height
K = 480 / _alto_crudo                                      # misma escala para las dos poses
ARRIBA = recortar(IMG / 'ff_marioneta_herrero.png', 0, escala=K)
ABAJO = recortar(IMG / 'ff_marioneta_herrero_golpe.png', 0, escala=K)
YUNQUE = recortar(IMG / 'ff_yunque.png', 250)
HEROE = recortar(IMG / 'ff_marioneta_heroe.png', 470, espejo=True)     # mira a la izquierda, hacia la forja


def opaco(fig):
    spr, pie = fig
    ys, xs = np.nonzero(np.asarray(spr)[..., 3] > 128)
    return xs - pie[0], ys - pie[1]                        # relativo a los pies


# cabeza del martillo en la pose de golpe: lo más a la derecha; su parte de abajo es donde toca el yunque
xs, ys = opaco(ABAJO)
cab = xs > xs.max() - 70
GOLPE = (float(xs[cab].mean()), float(ys[cab].max()))
# en la pose de arriba: lo más a la izquierda de la parte alta
xs, ys = opaco(ARRIBA)
alto = ys < ys.min() + 90
CIMA = (float(xs[alto].min() + 40), float(ys[alto].min() + 40))
# cara del yunque: la fila más alta de su mitad derecha
xs, ys = opaco(YUNQUE)
der = xs > np.median(xs)
CARA = (float(xs[der].mean()), float(ys[der].min()))
YX = HX + GOLPE[0] - CARA[0]                               # pies del yunque: su cara bajo el martillo
YUNQUE_TOP = FLOOR + CARA[1]

# la espada al rojo sobre el yunque: el martillo cae sobre la hoja
_esp = recortar(IMG / 'ff_espada_forja.png', 0, escala=1.0)[0]      # recorte normal: quita también el humo verdoso
ESPADA = _esp.resize((380, round(_esp.height * 380 / _esp.width)), Image.LANCZOS)
_a = np.asarray(ESPADA).copy()
_a[..., 3] = np.where(_a[..., 1].astype(int) > _a[..., 0].astype(int) - 10, 0, _a[..., 3])   # fuera las motas verdes del humo
ESPADA = Image.fromarray(_a, 'RGBA')
_filas = np.flatnonzero((_a[..., 3] > 128).sum(1) > ESPADA.width * 0.5)   # las filas de la hoja
HOJA_ARRIBA, HOJA_ABAJO = _filas[0], _filas[-1]
_r, _g, _b = (_a[..., k].astype(np.float32) for k in range(3))
_caliente = np.clip((_r - _b - 60) / 80, 0, 1)[..., None]            # dónde está al rojo (la hoja, no la empuñadura)
_rgb = _a[..., :3].astype(np.float32)
_frio = _rgb * (1 - _caliente) + (_rgb * [0.55, 0.32, 0.25]) * _caliente
_gris = _rgb.mean(2, keepdims=True)
_acero = _rgb * (1 - _caliente) + np.clip(_gris * [0.78, 0.82, 0.9] + 40, 0, 255) * _caliente
def _img(rgb): return Image.fromarray(np.dstack([rgb, _a[..., 3]]).clip(0, 255).astype(np.uint8), 'RGBA')
ESPADA_FRIA, ESPADA_ACERO = _img(_frio), _img(_acero)
MARTILLO_Y = FLOOR + GOLPE[1]                                # donde acaba el martillo al golpear
DY = MARTILLO_Y + (HOJA_ABAJO - HOJA_ARRIBA) - YUNQUE_TOP    # se baja el yunque lo que mide la hoja de grueso
YUNQUE_TOP += DY
ESPADA_XY = (HX + GOLPE[0] - ESPADA.width * 0.55, MARTILLO_Y - HOJA_ARRIBA)   # golpe a mitad de la hoja

# los golpes: empiezan pausados y se aceleran; luego el golpe final
GOLPES = [1.3]
for k in range(6):                                         # 7 golpes que se aceleran (25 eran demasiados)
    GOLPES.append(GOLPES[-1] + max(0.3, 0.8 * 0.8 ** k))
FINAL = GOLPES[-1] + 1.0
TODOS = GOLPES + [FINAL]


def herrero(t):
    """-> (figura, ángulo). Martillo arriba; se echa un poco atrás para coger impulso; al golpear cambia a la pose
    de abajo un instante y vuelve arriba."""
    for tg in TODOS:
        hueco = min(0.5, tg - max([g for g in TODOS if g < tg], default=tg - 1))
        if tg - 0.30 * hueco <= t < tg - 0.06:                           # impulso hacia atrás
            return ARRIBA, 5 * ease(seg(t, tg - 0.3 * hueco, tg - 0.06))
        if tg - 0.06 <= t < tg + 0.16:                                   # golpe
            return ABAJO, -4 * (1 - seg(t, tg, tg + 0.16))
    return ARRIBA, 0.0


def estela(c, t):
    """barrido del martillo de arriba a abajo en el instante del cambio de pose"""
    for tg in TODOS:
        f = seg(t, tg - 0.06, tg + 0.14)
        if 0 < f < 1:
            a = np.array([HX + CIMA[0], FLOOR + CIMA[1]]); b = np.array([HX + GOLPE[0], FLOOR + GOLPE[1]])
            ctrl = np.array([b[0] + 60, a[1] - 10])
            P = [(1 - u) ** 2 * a + 2 * (1 - u) * u * ctrl + u * u * b for u in np.linspace(0, 1, 14)]
            ov = capa(); d = ImageDraw.Draw(ov)
            for i in range(len(P) - 1):
                w = 6 + 34 * i / len(P)
                d.line([tuple(P[i]), tuple(P[i + 1])], fill=(255, 245, 215, int(190 * (1 - f) * i / len(P))), width=int(w))
            c.alpha_composite(ov.filter(ImageFilter.GaussianBlur(3)))


def chispas(c, x, y, f, n=16, fuerza=1.0):
    if not 0 <= f <= 1: return
    ov = capa(); d = ImageDraw.Draw(ov)
    rng = np.random.default_rng(int(x * 7 + y + n))
    for _ in range(n):
        a = rng.uniform(-np.pi, 0); v = rng.uniform(90, 260) * fuerza
        px, py = x + np.cos(a) * v * f, y + np.sin(a) * v * f + 300 * f * f
        d.line([px, py, px - np.cos(a) * 14, py - np.sin(a) * 14 - 8 * f], fill=(255, 200, 90, int(255 * (1 - f))), width=3)
    d.ellipse([x - 26, y - 14, x + 26, y + 14], fill=(255, 235, 170, int(200 * (1 - f) ** 2)))
    c.alpha_composite(ov.filter(ImageFilter.GaussianBlur(0.8)))


def brillo(c, x, y, r, a, color=(255, 120, 30)):
    if a <= 0: return
    ov = capa()
    ImageDraw.Draw(ov).ellipse([x - r, y - r, x + r, y + r], fill=color + (int(a),))
    c.alpha_composite(ov.filter(ImageFilter.GaussianBlur(r * 0.5)))


def texto(c, s, x, y, tam, al=255, color=(255, 214, 150)):
    if al <= 0: return
    ov = capa(); d = ImageDraw.Draw(ov)
    f = ImageFont.truetype(FUENTE, tam)
    w = d.textlength(s, font=f)
    d.text((x - w / 2 + 3, y + 3), s, font=f, fill=(20, 8, 0, int(al * 0.8)))
    d.text((x - w / 2, y), s, font=f, fill=color + (int(al),))
    c.alpha_composite(ov)


def fotograma(t):
    c = FONDO.copy()
    k = 0.6 + 0.22 * np.sin(t * 7.3) + 0.13 * np.sin(t * 13.1 + 1) + 0.05 * np.sin(t * 31.7)
    brillo(c, 250, 430, 330, 70 * k)                                    # la fragua
    hy, hb = saltitos([(FINAL + 0.2, FINAL + 0.7, 1, 40)], t)
    ha = 7 * (1 - ease(seg(t, FINAL, FINAL + 0.4))) + hb               # cabizbajo hasta el golpe final
    sombra_suelo(c, HEROE_X, FLOOR, hy, 130)
    sombra_suelo(c, YX, FLOOR, 0, 110)
    sombra_suelo(c, HX, FLOOR, 0, 120)
    fig, ang = herrero(t)
    poner(c, *fig, HX, FLOOR, ang, sombra_dx=12)
    poner(c, *YUNQUE, YX, FLOOR + DY, sombra_dx=12)                     # el yunque delante del martillo
    # la espada: cada golpe la pone más al rojo y se enfría entre golpe y golpe; con el golpe final queda de acero
    pulso = max([np.exp(-(t - tg) * 3.0) for tg in GOLPES if t >= tg] or [0.0])
    calor = min(1.0, 0.35 + 0.65 * pulso)
    esp = Image.blend(ESPADA_FRIA, ESPADA, calor)
    acero = ease(seg(t, FINAL, FINAL + 0.6))
    if acero > 0: esp = Image.blend(esp, ESPADA_ACERO, acero)
    salta = 6 * max([np.sin(np.pi * seg(t, tg, tg + 0.12)) for tg in TODOS if tg <= t < tg + 0.12] or [0.0])
    brillo(c, ESPADA_XY[0] + ESPADA.width * 0.6, ESPADA_XY[1] + HOJA_ARRIBA, 120, 130 * calor * (1 - acero))
    c.alpha_composite(esp, (int(ESPADA_XY[0]), int(ESPADA_XY[1] - salta)))
    if acero > 0:                                                       # destello del acero recién forjado
        brillo(c, ESPADA_XY[0] + ESPADA.width * 0.75, ESPADA_XY[1] + HOJA_ARRIBA, 40, 230 * np.sin(np.pi * seg(t, FINAL + 0.3, FINAL + 1.0)), (255, 255, 240))
    estela(c, t)
    poner(c, *HEROE, HEROE_X, FLOOR - hy, -ha, sombra_dx=12)
    for tg in GOLPES:
        chispas(c, HX + GOLPE[0], YUNQUE_TOP, (t - tg) / 0.45)
    chispas(c, HX + GOLPE[0], YUNQUE_TOP, (t - FINAL) / 0.7, 34, 1.8)
    sx = sy = 0
    for tg, fz in [(g, 3) for g in GOLPES] + [(FINAL, 12)]:
        if tg <= t < tg + 0.25:
            kk = (1 - (t - tg) / 0.25) * fz; sx += kk * np.sin(t * 97); sy += kk * np.cos(t * 83)
    if FINAL <= t < FINAL + 0.2:
        c.alpha_composite(Image.new('RGBA', (W, H), (255, 220, 170, int(150 * (1 - seg(t, FINAL, FINAL + 0.2))))))
    if sx or sy:
        z = 1 / 1.02
        c = c.transform((W, H), Image.AFFINE, (z, 0, W * (1 - z) / 2 - sx, 0, z, H * (1 - z) / 2 - sy), Image.BICUBIC)
    return oscurecer(c.convert('RGB'), min(1.0, t / 0.5) * (1 - seg(t, DUR - 1.0, DUR)))


if STILL is not None:
    print('golpes', [round(g, 2) for g in GOLPES], 'final', round(FINAL, 2))
    fotograma(STILL).save(SALIDA); print('guardado', SALIDA); sys.exit()
video(fotograma, DUR, SALIDA)
print('guardado', SALIDA)
