"""Primer montaje del tráiler (escenas 1-3): recorta las hojas 2x2 y las anima a pocos fps."""
import math
import random
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

CARPETA = Path(sys.argv[1])
SALIDA = CARPETA / 'prueba_trailer.mp4'
FFMPEG = r'C:\Program Files\Krita (x64)\bin\ffmpeg.exe'
W, H, FPS = 1280, 720, 24
random.seed(7)


def huecos(perfil, n):
    """Centro de la franja blanca del medio (la separación entre viñetas)."""
    medio = range(int(n * 0.4), int(n * 0.6))
    blancos = [i for i in medio if perfil[i] > 235]
    if not blancos:
        return n // 2, n // 2
    return min(blancos), max(blancos)


def trocear(ruta):
    img = Image.open(ruta).convert('RGB')
    gris = img.convert('L')
    cols = list(gris.resize((img.width, 1), Image.BOX).getdata())
    filas = list(gris.resize((1, img.height), Image.BOX).getdata())
    x0, x1 = huecos(cols, img.width)
    y0, y1 = huecos(filas, img.height)
    m = 3
    cajas = [(0, 0, x0 - m, y0 - m), (x1 + m, 0, img.width, y0 - m),
             (0, y1 + m, x0 - m, img.height), (x1 + m, y1 + m, img.width, img.height)]
    return [ajustar(img.crop(c)) for c in cajas]


def ajustar(img):
    """Al 16:9 de salida, recortando lo justo."""
    r = W / H
    if img.width / img.height > r:
        nw = int(img.height * r)
        img = img.crop(((img.width - nw) // 2, 0, (img.width - nw) // 2 + nw, img.height))
    else:
        nh = int(img.width / r)
        img = img.crop((0, (img.height - nh) // 2, img.width, (img.height - nh) // 2 + nh))
    return img.resize((W * 2 // 1, H * 2 // 1), Image.LANCZOS)   # el doble, para poder acercar sin perder


h01a, h01b, h02a, h02b, h03 = (trocear(CARPETA / f) for f in ('01A.png', '01B.png', '02A.png', '02B.png', '03.png'))
libro = ajustar(Image.open(CARPETA / '01_libro_abierto.png').convert('RGB'))
NEGRO = Image.new('RGB', (W * 2, H * 2))

# ---------- plano: (dibujo, segundos, opciones) ----------
plano = []


def p(img, seg, **op):
    plano.append((img, seg, op))


# 1. El libro
p(h01a[0], 1.3, entra=0.7)
p(h01a[1], 0.35)
p(h01a[2], 0.30, golpe=0.4)
p(h01a[3], 0.40, golpe=0.6)
for _ in range(2):
    p(h01b[0], 0.17)
    p(h01b[1], 0.17)
p(h01b[2], 0.40)
p(h01b[3], 0.55)
p(libro, 3.4, funde=0.4, acerca=0.06)
p(NEGRO, 0.35)
# 2. El duelo
p(h02a[0], 0.75, acerca=0.03)
p(h02a[1], 0.25)
p(h02a[2], 0.25, golpe=0.3)
p(h02a[3], 0.30, golpe=1.0, flash=True)
p(h02b[0], 0.35, golpe=0.3)
p(h02b[1], 0.45, golpe=1.0, flash=True)
p(h02b[2], 0.50)
p(h02b[3], 1.90, acerca=0.05)
p(NEGRO, 0.30)
# 3. La lluvia (bucle a 8 fps)
for i in range(36):
    p(h03[i % 4], 0.125, acerca_total=(i, 36, 0.07), sale=(1.0 if i >= 28 else 0))

# ---------- textos (narrador) ----------
FUENTE = ImageFont.truetype(r'C:\Windows\Fonts\cambriai.ttf', 46)
total = sum(s for _, s, _ in plano)
t_libro = sum(s for _, s, _ in plano[:8])
t_lluvia = total - 36 * 0.125
TEXTOS = [(1.0, 3.2, 'Érase una vez…'), (t_libro + 0.2, t_libro + 3.3, 'un caballero que lo tenía todo para ganar.'),
          (t_lluvia + 0.3, t_lluvia + 2.0, 'Y lo perdió todo…'), (t_lluvia + 2.2, t_lluvia + 4.3, '…en un solo combate.')]


def rotulo(texto):
    caja = FUENTE.getbbox(texto)
    tw, th = caja[2] - caja[0], caja[3] - caja[1]
    capa = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    sombra = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    x, y = (W - tw) // 2 - caja[0], H - 110 - caja[1]
    ImageDraw.Draw(sombra).text((x, y), texto, font=FUENTE, fill=(0, 0, 0, 255), stroke_width=6, stroke_fill=(0, 0, 0, 255))
    sombra = sombra.filter(ImageFilter.GaussianBlur(6))
    capa.alpha_composite(sombra)
    ImageDraw.Draw(capa).text((x, y), texto, font=FUENTE, fill=(245, 240, 228, 255), stroke_width=2, stroke_fill=(0, 0, 0, 255))
    return capa


ROTULOS = {t: rotulo(t) for _, _, t in TEXTOS}

# ---------- render ----------
ff = subprocess.Popen([FFMPEG, '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                       '-i', '-', '-c:v', 'h264_qsv', '-global_quality', '18', '-pix_fmt', 'nv12', str(SALIDA)], stdin=subprocess.PIPE)
t, anterior, temblor = 0.0, None, 0.0
for k, (img, seg, op) in enumerate(plano):
    n = max(1, round(seg * FPS))
    if op.get('golpe'):
        temblor = op['golpe']
    for f in range(n):
        u = f / n
        # cámara: acercamiento lento + temblor que se apaga
        z = 1.05 + op.get('acerca', 0) * u
        if 'acerca_total' in op:
            i, m, a = op['acerca_total']
            z = 1.05 + a * (i + u) / m
        dx = dy = 0
        if temblor > 0.02:
            dx, dy = random.uniform(-1, 1) * 22 * temblor, random.uniform(-1, 1) * 16 * temblor
            temblor *= 0.72
        cw, ch = W * 2 / z, H * 2 / z
        cx, cy = W + dx * 2, H + dy * 2
        cuadro = img.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize((W, H), Image.LANCZOS)
        if op.get('funde') and anterior is not None and f < op['funde'] * FPS:
            cuadro = Image.blend(anterior, cuadro, f / (op['funde'] * FPS))
        if op.get('flash') and f < 3:
            cuadro = Image.blend(cuadro, Image.new('RGB', (W, H), 'white'), [1.0, 0.7, 0.35][f])
        if op.get('entra') and t < op['entra']:
            cuadro = Image.blend(Image.new('RGB', (W, H)), cuadro, t / op['entra'])
        if op.get('sale'):
            resto = total - t
            if resto < 1.0:
                cuadro = Image.blend(Image.new('RGB', (W, H)), cuadro, max(0, resto))
        lienzo = cuadro.convert('RGBA')
        for a, b, texto in TEXTOS:
            if a <= t <= b:
                al = min(1, (t - a) / 0.35, (b - t) / 0.35)
                capa = ROTULOS[texto]
                if al < 1:
                    capa = capa.copy()
                    capa.putalpha(capa.getchannel('A').point(lambda v: int(v * al)))
                lienzo.alpha_composite(capa)
        ff.stdin.write(lienzo.convert('RGB').tobytes())
        t += 1 / FPS
        if f == n - 1:
            anterior = cuadro
ff.stdin.close()
print('codigo', ff.wait(), 'duracion', round(t, 2))
