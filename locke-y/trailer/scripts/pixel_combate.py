"""Tráiler en pixel art, escenas 1-3: el duelo con intercambio de golpes y la derrota bajo la lluvia.

Lienzo 320x180 ampliado x4. Los tiempos van en «tiempo de animación»; los golpes congelan la imagen un instante
(hit-stop) sin que el reloj de la animación avance, y las chispas, el temblor y el destello van en tiempo real.
Si existe Downloads/trailer_locke/fondo_duelo.png (Firefly) se usa de fondo; si no, uno pintado por código.
"""
import math
import random
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFont

PX = Path(sys.argv[1])
SALIDA = PX.parent / 'prueba_pixel.mp4'
FFMPEG = r'C:\Program Files\Krita (x64)\bin\ffmpeg.exe'
FUENTE = Path(__file__).with_name('PressStart2P.ttf')
W, H, ESC, FPS = 320, 180, 4, 24
SUELO = 151
random.seed(3)


def anim(quien, nombre, dire):
    d = PX / quien / 'Idle' / 'animations' / nombre / dire
    return [Image.open(f).convert('RGBA') for f in sorted(d.glob('frame_*.png'))]


A = {n: anim('heroe', n, 'east') for n in ('andar', 'correr', 'tajo', 'derrota', 'parar', 'estocada', 'recibir', 'espada_rota')}
B = {n: anim('rival', n, 'west') for n in ('espera', 'tajo', 'parar', 'barrido')}
A['quieto'] = [A['tajo'][0]]
PIES = {id(im): v[0].getbbox()[3] for v in list(A.values()) + list(B.values()) for im in v}   # cada frame, con los pies del primero de su animación


# ---------- fondo ----------
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


def fondo_codigo():
    img = Image.new('RGB', (W, H))
    col = [(26, 20, 44), (60, 30, 66), (120, 44, 70), (190, 78, 70), (236, 150, 84)]
    d, n = img.load(), len(col) - 1
    for y in range(H):
        v = y / (SUELO + 4) * n
        for x in range(W):
            i = min(int(v), n - 1)
            d[x, y] = col[i + 1] if (v - i) * 16 > BAYER[y % 4][x % 4] + 0.5 else col[i]
    dr, r = ImageDraw.Draw(img), random.Random(11)
    for _ in range(14):
        x, y, l = r.randrange(-40, W), r.randrange(8, 80), r.randrange(30, 90)
        dr.rectangle([x, y, x + l, y + 2], fill=(90, 40, 70))
        dr.rectangle([x + 8, y - 2, x + l - 10, y], fill=(90, 40, 70))
    for color, base, alto, sem, paso in (((70, 36, 72), SUELO - 18, 34, 5, 6), ((44, 26, 52), SUELO - 4, 22, 9, 4)):
        rr, h = random.Random(sem), base - alto / 2
        for x in range(0, W, paso):
            h = max(base - alto, min(base - 4, h + rr.uniform(-1, 1) * paso * 0.9))
            dr.rectangle([x, int(h), x + paso - 1, SUELO], fill=color)
    dr.rectangle([0, SUELO, W, H], fill=(44, 34, 42))
    dr.rectangle([0, SUELO, W, SUELO + 1], fill=(78, 56, 60))
    for _ in range(60):
        dr.point((r.randrange(W), r.randrange(SUELO + 3, H)), fill=(82, 60, 62))
    for x, inc in ((26, -2), (58, 1), (262, 2), (298, -1)):
        dr.line([(x, SUELO - 14), (x + inc, SUELO + 2)], fill=(120, 120, 132))
        dr.line([(x - 3 + inc // 3, SUELO - 10), (x + 3 + inc // 3, SUELO - 10)], fill=(90, 70, 60))
    return img


def fondo_firefly(ruta):
    img = Image.open(ruta).convert('RGB')
    r = W / H
    if img.width / img.height > r:
        nw = int(img.height * r)
        img = img.crop(((img.width - nw) // 2, 0, (img.width - nw) // 2 + nw, img.height))
    else:
        nh = int(img.width / r)
        img = img.crop((0, img.height - nh, img.width, img.height))
    return img.resize((W, H), Image.BOX).quantize(48, dither=Image.Dither.NONE).convert('RGB')


ruta_fondo = PX.parent / 'fondo_duelo.png'
ATARDECER = fondo_firefly(ruta_fondo) if ruta_fondo.exists() else fondo_codigo()
TORMENTA = ImageEnhance.Brightness(ImageEnhance.Color(ATARDECER).enhance(0.25)).enhance(0.45)
TORMENTA = Image.blend(TORMENTA, Image.new('RGB', (W, H), (40, 60, 90)), 0.25).quantize(32, dither=Image.Dither.NONE).convert('RGB')

# ---------- coreografía (tiempo de animación) ----------
# (inicio, fin, animación, fps, x inicial, x final, en bucle)
HEROE = [(2.8, 5.0, A['andar'], 8, 40, 120, True), (5.0, 5.6, A['quieto'], 1, 120, 120, True),
         (5.6, 6.0, A['correr'], 14, 120, 150, True), (6.0, 6.75, A['tajo'], 12, 150, 150, False),
         (6.75, 7.0, A['quieto'], 1, 150, 144, True), (7.0, 7.75, A['estocada'], 12, 144, 150, False),
         (7.75, 8.5, A['quieto'], 1, 150, 150, True), (8.5, 9.25, A['recibir'], 12, 150, 130, False),
         (9.25, 9.683, A['quieto'], 1, 130, 130, True), (9.683, 10.433, A['parar'], 12, 130, 128, False),
         (10.433, 10.533, A['quieto'], 1, 128, 128, True), (10.533, 11.283, A['espada_rota'], 12, 128, 122, False),
         (11.283, 12.017, A['espada_rota'][-1:], 1, 122, 122, True), (12.017, 12.917, A['derrota'], 10, 122, 108, False),
         (12.917, 99, A['derrota'][-1:], 1, 108, 108, True)]
RIVAL = [(0, 6.0, B['espera'], 6, 196, 196, True), (6.0, 6.75, B['tajo'], 12, 196, 196, False),
         (6.75, 7.25, B['espera'], 6, 196, 202, True), (7.25, 8.0, B['parar'], 12, 202, 206, False),
         (8.0, 8.75, B['barrido'], 12, 206, 194, False), (8.75, 9.6, B['espera'], 6, 194, 194, True),
         (9.6, 10.35, B['tajo'], 12, 194, 176, False), (10.35, 10.45, B['espera'], 6, 176, 176, True),
         (10.45, 11.2, B['barrido'], 12, 176, 172, False), (11.2, 11.6, B['espera'], 6, 172, 172, True),
         (11.6, 12.35, B['tajo'], 12, 172, 166, False), (12.35, 99, B['espera'], 6, 166, 166, True)]
# golpes: (tiempo de animación, x, y, fuerza, congelado en s, chispas)
GOLPES = [(6.5, 173, SUELO - 42, 1.0, 0.12, 26), (7.5, 182, SUELO - 36, 0.8, 0.10, 20), (8.583, 164, SUELO - 36, 1.2, 0.16, 18),
          (10.1, 150, SUELO - 52, 1.0, 0.12, 24), (11.033, 146, SUELO - 44, 2.0, 0.55, 46), (12.1, 140, SUELO - 32, 1.4, 0.22, 20)]
# planos cortos (x2): (desde, hasta, centro)
CERCA = [(7.0, 8.0, (186, SUELO - 40)), (9.6, 11.6, (158, SUELO - 40))]
T_ENTRA, T_LLUVIA, T_FIN = 2.8, 14.0, 19.0
TEXTOS = [(0.3, 2.6, 'Érase una vez…', 86), (2.9, 5.8, 'un caballero que lo tenía', 157), (2.9, 5.8, 'todo para ganar.', 168),
          (14.4, 16.2, 'Y lo perdió todo…', 164), (16.4, 18.6, '…en un solo combate.', 164)]

# del tiempo de animación al tiempo real (cada golpe añade su congelado)
REAL, extra = [], 0.0
for g in GOLPES:
    REAL.append(g[0] + extra)
    extra += g[4]
DURACION = T_FIN + extra


def a_animacion(t):
    a = t
    for (ta, _, _, _, d, _), tr in zip(GOLPES, REAL):
        if t > tr:
            a -= min(d, t - tr)
    return a


def pose(lista, t):
    for t0, t1, fr, fps, x0, x1, bucle in lista:
        if t0 <= t < t1:
            k = int((t - t0) * fps)
            k = k % len(fr) if bucle else min(k, len(fr) - 1)
            return fr[k], x0 + (x1 - x0) * (t - t0) / (t1 - t0), fr
    return None, 0, None


def poner(lienzo, img, cx, fr):
    lienzo.alpha_composite(img, (int(round(cx - img.width / 2)), SUELO - PIES[id(img)]))


# ---------- chispas ----------
CHISPAS = []
for (ta, x, y, f, d, n), tr in zip(GOLPES, REAL):
    r = random.Random(int(ta * 100))
    for _ in range(n):
        ang, vel = r.uniform(0, 2 * math.pi), r.uniform(40, 150) * (0.6 + 0.4 * f)
        CHISPAS.append((tr, x, y, math.cos(ang) * vel, math.sin(ang) * vel - 30, r.uniform(0.18, 0.45),
                        r.choice([(255, 250, 220), (255, 220, 110), (255, 170, 60)])))


def chispas(img, t):
    dr = ImageDraw.Draw(img)
    for t0, x, y, vx, vy, vida, col in CHISPAS:
        u = t - t0
        if 0 <= u < vida:
            px, py = x + vx * u, y + vy * u + 120 * u * u
            qx, qy = px - vx * 0.02, py - vy * 0.02
            dr.line([(qx, qy), (px, py)], fill=col + (255,))


def estrella(img, t):
    """Estrella de impacto de 2-3 fotogramas en el punto del golpe."""
    dr = ImageDraw.Draw(img)
    for (ta, x, y, f, d, n), tr in zip(GOLPES, REAL):
        u = t - tr
        if 0 <= u < 0.1 + d:
            l = int(10 * f * (1.2 - min(1, u / (0.1 + d))))
            for ang in range(0, 360, 45):
                k = l if ang % 90 == 0 else l // 2
                dr.line([(x, y), (x + math.cos(math.radians(ang)) * k, y + math.sin(math.radians(ang)) * k)], fill=(255, 255, 240, 255))


# ---------- textos ----------
LETRA = ImageFont.truetype(str(FUENTE), 8)


def texto(img, frase, y, alfa):
    capa = Image.new('RGBA', img.size, (0, 0, 0, 0))
    dr = ImageDraw.Draw(capa)
    dr.fontmode = '1'
    x, a = int((W - dr.textlength(frase, font=LETRA)) / 2), int(255 * alfa)
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (1, 1)):
        dr.text((x + dx, y + dy), frase, font=LETRA, fill=(0, 0, 0, a))
    dr.text((x, y), frase, font=LETRA, fill=(250, 240, 220, a))
    img.alpha_composite(capa)


def acercar(img, centro, z):
    cw, ch = int(W / z), int(H / z)
    x0 = max(0, min(W - cw, int(centro[0] - cw / 2)))
    y0 = max(0, min(H - ch, int(centro[1] - ch / 2)))
    return img.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.NEAREST)


NEGRO = Image.new('RGBA', (W, H), (0, 0, 0, 255))


def cuadro(t):
    a = a_animacion(t)
    if a < T_ENTRA:
        img = NEGRO.copy()
    elif a < T_LLUVIA:
        img = ATARDECER.convert('RGBA')
        fr, x, lista = pose(RIVAL, a)
        poner(img, fr, x, lista)
        fr, x, lista = pose(HEROE, a)
        poner(img, fr, x, lista)
        chispas(img, t)
        estrella(img, t)
        for d0, d1, c in CERCA:
            if d0 <= a < d1:
                img = acercar(img, c, 2)
        # temblor
        for (ta, x, y, f, d, n), tr in zip(GOLPES, REAL):
            u = t - tr
            if 0 <= u < d + 0.25:
                amp = 3 * f * (1 - u / (d + 0.25))
                r = random.Random(int(t * FPS))
                img = img.transform(img.size, Image.AFFINE, (1, 0, round(r.uniform(-amp, amp)), 0, 1, round(r.uniform(-amp, amp) * 0.6)),
                                    fillcolor=(0, 0, 0, 255))
            if 0 <= u < (3 if f >= 2 else 1) / FPS:          # destello
                img = Image.blend(img, Image.new('RGBA', (W, H), (255, 255, 255, 255)), 0.85 if f >= 2 else 0.55)
    else:                                                   # la lluvia
        img = TORMENTA.convert('RGBA')
        poner(img, A['derrota'][-1], 150, A['derrota'])
        z = 2.0 - 0.15 * (a - T_LLUVIA) / (T_FIN - T_LLUVIA)
        cw, ch = int(W / z), int(H / z)
        cx, cy = 150, SUELO - 22
        img = img.crop((cx - cw // 2, cy - ch // 2, cx - cw // 2 + cw, cy - ch // 2 + ch)).resize((W, H), Image.NEAREST)
        dr, r = ImageDraw.Draw(img), random.Random(int(a * 12))
        for _ in range(140):
            x, y = r.randrange(-20, W), r.randrange(-10, H)
            dr.line([(x, y), (x - 3, y + 7)], fill=(120, 140, 170, 170))
    for a0, a1, frase, y in TEXTOS:
        if a0 <= a <= a1:
            texto(img, frase, y, min(1, (a - a0) / 0.3, (a1 - a) / 0.3))
    if T_ENTRA <= a < T_ENTRA + 0.5:
        img = Image.blend(NEGRO, img, (a - T_ENTRA) / 0.5)
    if a > T_FIN - 1.0:
        img = Image.blend(NEGRO, img, max(0.0, T_FIN - a))
    return img


ff = subprocess.Popen([FFMPEG, '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W * ESC}x{H * ESC}',
                       '-r', str(FPS), '-i', '-', '-c:v', 'h264_qsv', '-global_quality', '16', '-pix_fmt', 'nv12', str(SALIDA)],
                      stdin=subprocess.PIPE)
for f in range(int(DURACION * FPS)):
    ff.stdin.write(cuadro(f / FPS).convert('RGB').resize((W * ESC, H * ESC), Image.NEAREST).tobytes())
ff.stdin.close()
print('codigo', ff.wait(), 'segundos', round(DURACION, 2), 'fondo', 'firefly' if ruta_fondo.exists() else 'codigo')
