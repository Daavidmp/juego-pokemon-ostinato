"""Prólogo, «los tres» (GUION.md, secuencia 1). El caballero, invicto, contra tres enemigos que también atacan:
- el bandido le lanza un porrazo, el caballero lo para con el escudo y lo tumba de un tajo;
- el soldado le clava la lanza, el caballero la esquiva de un salto y lo tumba de un tajo;
- el bruto entra haciendo temblar el suelo; su hachazo se clava en el suelo porque el caballero lo esquiva; el primer
  tajo ni lo mueve, el segundo lo tambalea, contraataca y el caballero lo aguanta con el escudo; el tercero lo tumba.
Los derrotados caen de espaldas y el titiritero se los lleva a rastras. Saltito de orgullo; sin fundido: empalma
con el duelo, que empieza con el caballero ya en su sitio.

    python3 marionetas_prologo.py <carpeta imagenes> <salida.mp4> [--still t]
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from marionetas_comun import (W, H, recortar, fondo, pista, saltitos, poner, capa, sombra_suelo, oscurecer, video,
                              seg, ease)

IMG = Path(sys.argv[1]); SALIDA = Path(sys.argv[2])
STILL = float(sys.argv[sys.argv.index('--still') + 1]) if '--still' in sys.argv else None
DUR = 17.6                        # sin fundido final: empalma con el duelo (mismo campo)
FLOOR = 912                       # hierba del campo del castillo (como en el duelo)

FONDO = fondo(IMG / 'fondo_duelo_marionetas.png')
HEROE = recortar(IMG / 'ff_marioneta_heroe.png', 500)
BANDIDO = recortar(IMG / 'ff_marioneta_bandido.png', 440, espejo=True, distancia=True)   # Firefly lo dio a la derecha
SOLDADO = recortar(IMG / 'ff_marioneta_soldado.png', 470, distancia=True)
BRUTO = recortar(IMG / 'ff_marioneta_bruto.png', 640, distancia=True)


def punta_de(fig, donde):
    """punta del arma en el recorte, relativa a los pies: 'derecha' (espada del héroe), 'izquierda' (lanza, hacha)
    o 'arriba' (porra en alto)"""
    spr, pie = fig
    ys, xs = np.nonzero(np.asarray(spr)[..., 3] > 128)
    i = {'derecha': np.argmax(xs), 'izquierda': np.argmin(xs), 'arriba': np.argmin(ys)}[donde]
    return xs[i] - pie[0], ys[i] - pie[1]


PUNTAS = {'heroe': punta_de(HEROE, 'derecha'), 'bandido': punta_de(BANDIDO, 'arriba'),
          'soldado': punta_de(SOLDADO, 'izquierda'), 'bruto': punta_de(BRUTO, 'izquierda')}

# ---------------------------------------------------------------- coreografía
# tajos del héroe: (momento del golpe, avance)
TAJOS = [(4.6, 60), (7.7, 150), (12.4, 120), (12.9, 120), (15.2, 140)]
H_CLAVES = [(0.5, -300, 0, 0), (2.5, 640, 0, 0),
            (3.80, 640, 0, 0), (3.90, 605, 0, 9), (4.25, 640, 0, 0),                    # para el porrazo
            (6.72, 640, 0, 0), (6.86, 585, 60, 9), (7.05, 560, 0, 0), (7.4, 640, 0, 0),  # esquiva la lanza
            (11.28, 640, 0, 0), (11.44, 555, 70, 10), (11.62, 520, 0, 0), (12.05, 620, 0, 0),   # esquiva el hachazo
            (13.86, 620, 0, 0), (13.96, 560, 0, 11), (14.25, 530, 0, 4), (14.7, 620, 0, 0)]      # aguanta el hachazo
H_SALTOS = [(0.5, 2.5, 5, 22), (16.2, 16.8, 1, 46)]

B_CLAVES = [(2.6, 2150, 0, 0), (3.5, 1090, 0, 0),
            (3.52, 1090, 0, 0), (3.70, 1112, 0, -9), (3.82, 980, 0, 24), (4.25, 1090, 0, 0)]   # porrazo
B_SALTOS = [(2.6, 3.5, 6, 26)]
B_CAE = 4.6

S_CLAVES = [(5.6, 2250, 0, 0), (6.5, 1150, 0, 0),
            (6.58, 1150, 0, 0), (6.80, 1195, 0, -4), (6.92, 1000, 0, 7), (7.4, 1150, 0, 0)]     # lanzazo
S_SALTOS = [(5.6, 6.5, 5, 18)]
S_CAE = 7.7

PASOS_BRUTO = [9.0, 9.7, 10.4]    # BUM… BUM… BUM
BR_CLAVES = [(10.4, 1330, 0, 0), (11.0, 1330, 0, 0), (11.35, 1350, 0, -10), (11.55, 1300, 0, 24),   # hachazo al suelo
             (11.8, 1300, 0, 24), (12.3, 1330, 0, 0),
             (12.9, 1330, 0, 0), (13.2, 1380, 0, -9), (13.42, 1355, 0, -3),                          # se tambalea
             (13.62, 1370, 0, -12), (13.86, 1310, 0, 20), (14.3, 1330, 0, 0)]                        # contraataca
BRUTO_CAE = 15.2

GOLPES = [  # (momento, x, y, fuerza): chispa + temblor
    (3.82, 770, 620, 6), (4.6, 990, 600, 7), (7.7, 1040, 600, 7), (12.4, 1040, 520, 4), (12.9, 1040, 560, 8),
    (13.86, 760, 600, 9), (15.2, 1040, 540, 12)]
TEMBLORES = [(tp, 9) for tp in PASOS_BRUTO] + [(11.55, 14), (BRUTO_CAE + 0.75, 18)]


def cae(t, t0, x0, dur=0.55):
    """derrotado (mira a la izquierda): retrocede, cae de espaldas, rebota y se queda tendido; luego el titiritero
    lo saca a rastras. -> (x, alto, ang)"""
    x = x0 + 70 * ease(seg(t, t0, t0 + 0.2))
    q = seg(t, t0 + 0.1, t0 + 0.1 + dur)
    ang = -88 * q * q
    fin = t0 + 0.1 + dur
    if t >= fin: ang += 6 * np.sin(np.pi * seg(t, fin, fin + 0.2))
    x += 1400 * ease(seg(t, fin + 0.9, fin + 1.5))
    return x, 0.0, ang


def heroe(t):
    x, alto, ang, _, _ = pista(H_CLAVES, t)
    s, b = saltitos(H_SALTOS, t); alto += s; ang += b
    for tg, avance in TAJOS:                                            # impulso atrás, tajo y vuelta
        if tg - 0.40 <= t < tg - 0.12:
            q = ease(seg(t, tg - 0.40, tg - 0.12)); x -= 25 * q; ang += 11 * q
        elif tg - 0.12 <= t < tg:
            q = ease(seg(t, tg - 0.12, tg)); x += -25 + (avance + 25) * q; ang += 11 - 35 * q
        elif tg <= t < tg + 0.5:
            q = ease(seg(t, tg, tg + 0.5)); x += avance * (1 - q); ang -= 24 * (1 - q)
    ang += 7 * ease(seg(t, 10.5, 10.9)) * (1 - ease(seg(t, 11.0, 11.2)))   # mira arriba al bruto
    if 14.5 <= t < 15.0: ang += 4 * np.sin(np.pi * seg(t, 14.5, 15.0))    # se lo piensa
    return x, alto, ang + 3 * np.sin(t * 3.1) * (t > 2.5)


def bandido(t):
    if t >= B_CAE: return cae(t, B_CAE, 1090)
    x, alto, ang, _, _ = pista(B_CLAVES, t)
    s, _ = saltitos(B_SALTOS, t)
    return x, alto + s, ang


def soldado(t):
    if t >= S_CAE: return cae(t, S_CAE, 1150)
    x, alto, ang, _, _ = pista(S_CLAVES, t)
    s, _ = saltitos(S_SALTOS, t)
    return x, alto + s, ang


def bruto(t):
    if t < 10.4:
        x = 2300 - sum(990 / 3 * ease(seg(t, tp - 0.45, tp)) for tp in PASOS_BRUTO)
        alto = sum(np.sin(np.pi * seg(t, tp - 0.45, tp)) * 28 for tp in PASOS_BRUTO if tp - 0.45 <= t < tp)
        return x, alto, 0.0
    x, alto, ang, _, _ = pista(BR_CLAVES, t)
    if 12.4 <= t < 12.6: x += 4 * np.sin(t * 120)                       # el primer tajo ni lo mueve
    if t >= BRUTO_CAE:                                                  # cae como un árbol, de espaldas
        x += 40 * ease(seg(t, BRUTO_CAE, BRUTO_CAE + 0.25)) + 1500 * ease(seg(t, 16.7, 17.3))   # se lo llevan a rastras
        q = seg(t, BRUTO_CAE + 0.15, BRUTO_CAE + 0.75)
        ang = -88 * q * q + 4 * np.sin(np.pi * seg(t, BRUTO_CAE + 0.75, BRUTO_CAE + 0.95)) * (q >= 1)
    return x, alto, ang


ESTADOS = {'heroe': heroe, 'bandido': bandido, 'soldado': soldado, 'bruto': bruto}


def punta(quien, t):
    x, alto, ang = ESTADOS[quien](t)
    px, py = PUNTAS[quien]
    a = np.radians(ang)
    return (x + px * np.cos(a) + py * np.sin(a), FLOOR - alto - px * np.sin(a) + py * np.cos(a))


def estela(c, quien, t, umbral=900):
    """cinta que sigue la punta del arma, solo cuando va rápida (ataques, no al andar)"""
    pts = [punta(quien, t - i / 96) for i in range(10)]
    v = np.hypot(pts[0][0] - pts[3][0], pts[0][1] - pts[3][1]) * 32
    f = min(1.0, (v - umbral) / 800)
    if f <= 0: return
    ov = capa(); d = ImageDraw.Draw(ov)
    P = np.array(pts, np.float32); n = len(P)
    for i in range(n - 1):
        a, b = P[i], P[i + 1]
        tv = b - a; L = np.hypot(*tv) + 1e-6; nr = np.array([-tv[1], tv[0]]) / L
        w0, w1 = 26 * (1 - i / n), 26 * (1 - (i + 1) / n)
        d.polygon([tuple(a + nr * w0 * 0.2), tuple(b + nr * w1 * 0.2), tuple(b - nr * w1), tuple(a - nr * w0)],
                  fill=(255, 248, 220, int(200 * f * (1 - i / n) ** 1.3)))
    c.alpha_composite(ov.filter(ImageFilter.GaussianBlur(1.6)))


def chispa(c, x, y, f, fuerza):
    if not 0 <= f <= 1: return
    ov = capa(); d = ImageDraw.Draw(ov)
    R = (30 + 8 * fuerza) * (0.4 + f); al = int(255 * (1 - f))
    for i in range(10):
        a = i * np.pi / 5 + 0.3 + fuerza
        d.line([x + np.cos(a) * R * 0.3, y + np.sin(a) * R * 0.3, x + np.cos(a) * R, y + np.sin(a) * R], fill=(255, 240, 170, al), width=5)
    d.ellipse([x - 10 - fuerza, y - 10 - fuerza, x + 10 + fuerza, y + 10 + fuerza], fill=(255, 255, 230, al))
    c.alpha_composite(ov)


def polvo(c, x, f, ancho=160):
    if not 0 <= f <= 1: return
    ov = capa(); d = ImageDraw.Draw(ov)
    rng = np.random.default_rng(int(x))
    for _ in range(11):
        dx = rng.uniform(-1, 1); r = 16 + 30 * f * rng.uniform(0.6, 1.2)
        cx, cy = x + dx * ancho * (0.3 + f), FLOOR - 6 - 50 * f * rng.uniform(0.2, 1)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(190, 150, 95, int(150 * (1 - f))))
    c.alpha_composite(ov.filter(ImageFilter.GaussianBlur(4)))


HACHA_SUELO = punta('bruto', 11.55)[0]                                  # donde se clava el hacha


def enemigo(c, t, fig, quien, t_cae, visible):
    if not visible: return
    x, alto, ang = ESTADOS[quien](t)
    tumbado = min(1, -min(ang, 0) / 88) if t >= t_cae else 0
    sombra_suelo(c, x + 220 * tumbado, FLOOR, alto, 110 + 120 * tumbado)
    poner(c, *fig, x, FLOOR - alto, ang, sombra_dx=20, suelo=FLOOR if t >= t_cae else None)
    estela(c, quien, t)
    polvo(c, x + 220, (t - t_cae - 0.65) / 0.5, 200)


def fotograma(t):
    c = FONDO.copy()
    enemigo(c, t, BANDIDO, 'bandido', B_CAE, 2.5 <= t < B_CAE + 2.2)
    enemigo(c, t, SOLDADO, 'soldado', S_CAE, 5.5 <= t < S_CAE + 2.2)
    if t >= 8.4:                                                         # el bruto
        x, alto, ang = bruto(t)
        cayendo = t >= BRUTO_CAE
        sombra_suelo(c, x + (250 * min(1, -ang / 88) if cayendo else 0), FLOOR, alto, 150 + 180 * (t >= BRUTO_CAE + 0.75))
        poner(c, *BRUTO, x, FLOOR - alto, ang, sombra_dx=22, suelo=FLOOR if cayendo else None)
        estela(c, 'bruto', t, 700)
        for tp in PASOS_BRUTO: polvo(c, x, (t - tp) / 0.5, 120)
        polvo(c, HACHA_SUELO, (t - 11.55) / 0.6, 140)
        polvo(c, x + 330, (t - BRUTO_CAE - 0.75) / 0.7, 320)
    hx, hy, ha = heroe(t)
    sombra_suelo(c, hx, FLOOR, hy, 140)
    poner(c, *HEROE, hx, FLOOR - hy, ha, sombra_dx=20)
    estela(c, 'heroe', t, 500)
    sx = sy = 0
    for t0, x, y, fz in GOLPES:
        chispa(c, x, y, (t - t0) / 0.3, fz)
    for t0, fz in [(g[0], g[3]) for g in GOLPES] + TEMBLORES:
        if t0 <= t < t0 + 0.35:
            k = (1 - (t - t0) / 0.35) * fz; sx += k * np.sin(t * 97); sy += k * np.cos(t * 83)
    if sx or sy:
        z = 1 / 1.03
        c = c.transform((W, H), Image.AFFINE, (z, 0, W * (1 - z) / 2 - sx, 0, z, H * (1 - z) / 2 - sy), Image.BICUBIC)
    return oscurecer(c.convert('RGB'), min(1.0, t / 0.5))


if STILL is not None:
    fotograma(STILL).save(SALIDA); print('guardado', SALIDA); sys.exit()
video(fotograma, DUR, SALIDA)
print('guardado', SALIDA)
