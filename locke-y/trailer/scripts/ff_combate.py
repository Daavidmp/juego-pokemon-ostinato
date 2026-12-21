"""Tráiler pixel art con las hojas de Firefly: llegan los dos caballeros, primeros planos, combate (A, B, C) y lluvia."""
import math
import random
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
from hojas import recortar  # noqa: E402

T = Path(sys.argv[1])                                  # Downloads/trailer_locke
SALIDA = T / 'prueba_pixel_firefly.mp4'
FFMPEG = r'C:\Program Files\Krita (x64)\bin\ffmpeg.exe'
W, H, ESC, FPS = 320, 180, 4, 24
SUELO, CX = 154, 160

# ---------- material ----------
HER = recortar(T / 'ff_heroe_andar.png', 54)
RIV = recortar(T / 'ff_rival_andar.png', 58)
CA = recortar(T / 'ff_combate_A.png', 54, 0.45)
esc_combate = recortar.ultima_escala
CB = recortar(T / 'ff_combate_B.png', 54, esc=esc_combate)
CC = recortar(T / 'ff_combate_C.png', 54, esc=esc_combate)


def centros(fr):
    """Centro del caballero de la izquierda y del de la derecha en un fotograma de combate, respecto al ancla."""
    img, ax, _ = fr
    bb_i = img.crop((0, 0, int(img.width * 0.45), img.height)).getbbox()
    bb_d = img.crop((int(img.width * 0.55), 0, img.width, img.height)).getbbox()
    return (bb_i[0] + bb_i[2]) / 2 - ax, int(img.width * 0.55) + (bb_d[0] + bb_d[2]) / 2 - ax


dh, dr_ = centros(CA[0])
HX, RX = CX + dh, CX + dr_                              # donde acaban de andar: justo donde empieza el combate


def fondo(ruta):
    img = Image.open(ruta).convert('RGB')
    nh = int(img.width / (W / H))
    img = img.crop((0, img.height - nh, img.width, img.height)) if nh <= img.height else img
    return img.resize((W, H), Image.BOX).quantize(48, dither=Image.Dither.NONE).convert('RGB')


ATARDECER = fondo(T / 'fondo_duelo.png')
TORMENTA = ImageEnhance.Brightness(ImageEnhance.Color(ATARDECER).enhance(0.25)).enhance(0.45)
TORMENTA = Image.blend(TORMENTA, Image.new('RGB', (W, H), (40, 60, 90)), 0.25).quantize(32, dither=Image.Dither.NONE).convert('RGB')
NEGRO = Image.new('RGBA', (W, H), (0, 0, 0, 255))
LETRA = ImageFont.truetype(str(Path(__file__).with_name('PressStart2P.ttf')), 8)


def poner(lienzo, fr, x):
    img, ax, ay = fr
    lienzo.alpha_composite(img, (int(round(x - ax)), SUELO - int(ay)))


def texto(img, frase, y, alfa):
    capa = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    d.fontmode = '1'
    x, a = int((W - d.textlength(frase, font=LETRA)) / 2), int(255 * alfa)
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (1, 1)):
        d.text((x + dx, y + dy), frase, font=LETRA, fill=(0, 0, 0, a))
    d.text((x, y), frase, font=LETRA, fill=(250, 240, 220, a))
    img.alpha_composite(capa)


def acercar(img, cx, cy, z):
    cw, ch = int(W / z), int(H / z)
    x0, y0 = max(0, min(W - cw, int(cx - cw / 2))), max(0, min(H - ch, int(cy - ch / 2)))
    return img.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.NEAREST)


# ---------- guion: cada plano es (duración, función(t_local) -> imagen) ----------
PLANOS, GOLPES = [], []          # GOLPES: (tiempo real, x, y, fuerza)


def plano(dur, f):
    PLANOS.append((sum(p[1] for p in PLANOS), dur, f))


def quietos(img):
    poner(img, HER[0], HX)
    poner(img, RIV[0], RX)


plano(2.6, lambda t: NEGRO.copy())


def llega_heroe(t, dur=2.8):
    img = ATARDECER.convert('RGBA')
    poner(img, HER[int(t * 8) % 8], 10 + (HX - 10) * min(1, t / (dur - 0.3)) if t < dur - 0.3 else HX)
    if t >= dur - 0.3:
        img = ATARDECER.convert('RGBA')
        poner(img, HER[0], HX)
    return img


plano(2.8, llega_heroe)


def llega_rival(t, dur=2.4):
    img = ATARDECER.convert('RGBA')
    poner(img, HER[0], HX)
    u = min(1, t / (dur - 0.3))
    poner(img, RIV[int(t * 7) % 8] if u < 1 else RIV[0], W + 30 + (RX - W - 30) * u)
    return img


plano(2.4, llega_rival)


def cara(quien, t):
    img = ATARDECER.convert('RGBA')
    quietos(img)
    x = HX if quien == 'h' else RX
    return acercar(img, x, SUELO - 46, 3.0 + 0.3 * t / 2)


plano(2.0, lambda t: cara('h', t))
plano(2.0, lambda t: cara('r', t))


def combate(frames, duraciones, golpes):
    inicio = sum(p[1] for p in PLANOS)
    marcas, acum = [], 0
    for d in duraciones:
        marcas.append(acum)
        acum += d
    for i, fuerza in golpes:
        GOLPES.append((inicio + marcas[i], CX + 2, SUELO - 40, fuerza))

    def f(t):
        img = ATARDECER.convert('RGBA')
        k = max(i for i, m in enumerate(marcas) if m <= t)
        poner(img, frames[k], CX)
        return img
    plano(acum, f)


combate(CA, [0.4, 0.22, 0.28, 0.4, 0.3, 0.4, 0.28, 0.45], [(3, 1.0), (5, 0.7)])
combate(CB, [0.28, 0.2, 0.4, 0.26, 0.2, 0.45, 0.3, 0.45], [(2, 0.9), (5, 1.3)])
combate(CC, [0.32, 0.3, 0.4, 0.7, 0.6, 0.35, 0.45, 1.5], [(2, 1.0), (3, 2.0), (5, 1.4)])


def lluvia(t, dur=4.8):
    img = TORMENTA.convert('RGBA')
    poner(img, CC[-1], CX)
    img = acercar(img, CX + 4, SUELO - 26, 2.0 - 0.15 * t / dur)
    d, r = ImageDraw.Draw(img), random.Random(int(t * 12))
    for _ in range(140):
        x, y = r.randrange(-20, W), r.randrange(-10, H)
        d.line([(x, y), (x - 3, y + 7)], fill=(120, 140, 170, 170))
    return img


plano(4.8, lluvia)
TOTAL = sum(p[1] for p in PLANOS)
t_lluvia = PLANOS[-1][0]
TEXTOS = [(0.3, 2.3, 'Érase una vez…', 86), (2.8, 5.4, 'un caballero que lo tenía', 157), (2.8, 5.4, 'todo para ganar.', 168),
          (t_lluvia + 0.4, t_lluvia + 2.2, 'Y lo perdió todo…', 164), (t_lluvia + 2.4, t_lluvia + 4.4, '…en un solo combate.', 164)]

# chispas de cada golpe
CHISPAS = []
for tg, x, y, f in GOLPES:
    r = random.Random(int(tg * 100))
    for _ in range(int(18 * f) + 8):
        a, v = r.uniform(0, 2 * math.pi), r.uniform(40, 150) * (0.6 + 0.4 * f)
        CHISPAS.append((tg, x, y, math.cos(a) * v, math.sin(a) * v - 30, r.uniform(0.18, 0.45),
                        r.choice([(255, 250, 220), (255, 220, 110), (255, 170, 60)])))


def efectos(img, t):
    d = ImageDraw.Draw(img)
    for t0, x, y, vx, vy, vida, col in CHISPAS:
        u = t - t0
        if 0 <= u < vida:
            px, py = x + vx * u, y + vy * u + 120 * u * u
            d.line([(px - vx * 0.02, py - vy * 0.02), (px, py)], fill=col + (255,))
    for tg, x, y, f in GOLPES:
        u = t - tg
        if 0 <= u < 0.3:
            amp = 3 * f * (1 - u / 0.3)
            r = random.Random(int(t * FPS))
            img = img.transform(img.size, Image.AFFINE, (1, 0, round(r.uniform(-amp, amp)), 0, 1, round(r.uniform(-amp, amp) * 0.6)),
                                fillcolor=(0, 0, 0, 255))
        if 0 <= u < (3 if f >= 2 else 1) / FPS:
            img = Image.blend(img, Image.new('RGBA', (W, H), (255, 255, 255, 255)), 0.85 if f >= 2 else 0.5)
    return img


ff = subprocess.Popen([FFMPEG, '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W * ESC}x{H * ESC}',
                       '-r', str(FPS), '-i', '-', '-c:v', 'h264_qsv', '-global_quality', '16', '-pix_fmt', 'nv12', str(SALIDA)],
                      stdin=subprocess.PIPE)
for n in range(int(TOTAL * FPS)):
    t = n / FPS
    t0, dur, f = next(p for p in reversed(PLANOS) if p[0] <= t)
    img = efectos(f(t - t0), t)
    for a, b, frase, y in TEXTOS:
        if a <= t <= b:
            texto(img, frase, y, min(1, (t - a) / 0.3, (b - t) / 0.3))
    if 2.6 <= t < 3.1:
        img = Image.blend(NEGRO, img, (t - 2.6) / 0.5)
    if t > TOTAL - 1.0:
        img = Image.blend(NEGRO, img, max(0.0, TOTAL - t))
    ff.stdin.write(img.convert('RGB').resize((W * ESC, H * ESC), Image.NEAREST).tobytes())
ff.stdin.close()
print('codigo', ff.wait(), 'segundos', round(TOTAL, 2), 'HX', round(HX), 'RX', round(RX))
