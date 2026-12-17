"""Simula un combate (SIN abrir el juego) con las dos formas del Mawile fantasma, para ver su tamano, su sitio y sus animaciones.
  python3 sim_combate.py <carpeta del juego> <salida.mp4>
Pantalla de combate de Essentials (512x384, x2 en el video). El rival es un Mudkip de los animados del juego. Escenas: comparativa de tamano; entra Mawile (Presa Fantasma);
megaevoluciona; la animacion de Presa Espectro sobre el rival; el 4 % del turno. Los Mawile van a su tamano ACTUAL (cuadros 128 y 192, x2 como los animados del juego).
"""
import math
import os
import subprocess
import sys

import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont

JUEGO, SALIDA = sys.argv[1], sys.argv[2]   # --ajustado: usa los cuadros mas pequenos (aj_*)
DL = "/mnt/c/Users/david.martinez/Downloads/"
AQUI = os.path.dirname(os.path.abspath(__file__))
FPS, W, H, ESC = 30, 512, 384, 2
G = os.path.join(JUEGO, "Graphics")


def rgba(p):
    return Image.open(p).convert("RGBA")


def tira(p, cuadro):
    t = rgba(p)
    n = t.width // cuadro
    return [t.crop((i * cuadro, 0, (i + 1) * cuadro, t.height)) for i in range(n)]


def frames(d, n):
    return [rgba(os.path.join(d, "frame_%d.png" % i)) for i in range(n)]


def x2(im):
    return im.resize((im.width * 2, im.height * 2), Image.NEAREST)


# ---- sprites
mud = [x2(f) for f in tira(os.path.join(G, "Pokemon", "Animados", "Front", "MUDKIP.png"), 49)]
maw_o = [x2(f) for f in tira(os.path.join(G, "Pokemon", "Animados", "Back", "MAWILE.png"), 82)]
maw_of = [x2(f) for f in tira(os.path.join(G, "Pokemon", "Animados", "Front", "MAWILE.png"), 80)]
AJ = "--ajustado" in sys.argv
base_e = [x2(f) for f in frames(os.path.join(AQUI, "aj_base_espaldas", "frames") if AJ else DL + "mawile_fantasma_frames/espaldas/frames", 8)]
base_f = [x2(f) for f in frames(os.path.join(AQUI, "aj_base_frente", "frames") if AJ else DL + "mawile_fantasma_frames/frames", 8)]
mega_e = [x2(f) for f in frames(os.path.join(AQUI, "aj_mega_espaldas", "frames") if AJ else DL + "mawile_mega_frames/espaldas/frames", 6)]
mega_f = [x2(f) for f in frames(os.path.join(AQUI, "aj_mega_frente", "frames") if AJ else DL + "mawile_mega_frames/frente/frames", 6)]
fx = [x2(f) for f in frames(os.path.join(AQUI, "aj_efecto" if AJ else "efecto_mandibulas_192", "frames"), 8)]
# el fondo: cueva
bg = rgba(os.path.join(G, "Battlebacks", "cave1_bg.png"))
b0 = rgba(os.path.join(G, "Battlebacks", "cave1_base0.png"))
b1 = rgba(os.path.join(G, "Battlebacks", "cave1_base1.png"))
escena = Image.new("RGBA", (W, H), (20, 18, 30, 255))
escena.alpha_composite(bg, (0, 0))
for x in range(0, W, b0.width):
    escena.alpha_composite(b0, (x, 288 - 20))
d0 = ImageDraw.Draw(escena)
d0.rectangle([0, 332, W, H], fill=(26, 22, 36, 255))
escena.alpha_composite(b1, (W - b1.width - 10, 96))
FONT = ImageFont.truetype(os.path.join(G, "..", "Fonts", "OstEtiqueta.ttf"), 22)
FONTP = ImageFont.truetype(os.path.join(G, "..", "Fonts", "OstEtiqueta.ttf"), 14)
PIES_J, PIES_R = (150, 330), (385, 214)       # donde apoyan los pies (el jugador de espaldas, el rival de frente)


def pega(im, spr, pies, alfa=1.0, dx=0, dy=0):
    s = spr
    if alfa < 1.0:
        a = s.getchannel("A").point(lambda v: int(v * alfa)); s = s.copy(); s.putalpha(a)
    im.alpha_composite(s, (int(pies[0] - s.width / 2 + dx), int(pies[1] - s.height + dy)))


def blanco(spr, k):
    """el sprite pasado a blanco en una proporcion k (0..1): entrar y megaevolucionar"""
    a = np.array(spr).astype(float)
    a[..., :3] = a[..., :3] * (1 - k) + 255 * k
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def texto(im, linea, linea2=None):
    d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([0, H - 64, W, H], fill=(0, 0, 0, 215)); d.line([0, H - 64, W, H - 64], fill=(255, 255, 255, 120))
    d.text((24, H - 54), linea, font=FONT, fill=(255, 255, 255, 255))
    if linea2:
        d.text((24, H - 28), linea2, font=FONTP, fill=(200, 190, 230, 255))


def aviso(im, nombre, habilidad, k):
    """el cartelito de habilidad de arriba a la izquierda (entra deslizando)"""
    d = ImageDraw.Draw(im, "RGBA")
    x = -230 + 240 * min(k, 1.0) if k < 1.0 else 10
    d.rectangle([x, 46, x + 220, 86], fill=(30, 20, 50, 235), outline=(190, 150, 255, 255))
    d.text((x + 8, 50), nombre, font=FONTP, fill=(255, 255, 255, 255))
    d.text((x + 8, 66), habilidad, font=FONT, fill=(255, 210, 255, 255))


def barra(im, pct, nombre="Mudkip"):
    d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([10, 10, 190, 42], fill=(20, 20, 30, 225), outline=(255, 255, 255, 200))
    d.text((16, 12), nombre + "  Nv. 14", font=FONTP, fill=(255, 255, 255, 255))
    d.rectangle([16, 31, 184, 37], fill=(70, 70, 70, 255))
    col = (80, 220, 120, 255) if pct > 0.5 else (240, 200, 60, 255)
    d.rectangle([16, 31, 16 + int(168 * pct), 37], fill=col)


# ---- guion: (inicio, fin) en segundos
T_COMP = 4.0
T_ENTRA = T_COMP + 1.2
T_HAB1 = T_ENTRA + 1.4
T_MEGA = T_HAB1 + 2.6
T_MEGA_FIN = T_MEGA + 1.8
T_FX = T_MEGA_FIN + 1.0
T_FX_FIN = T_FX + 8 * 0.16 + 0.4
T_TXT = T_FX_FIN + 2.4
T_DRENA = T_TXT + 0.3
T_FIN = T_DRENA + 3.6
TOTAL = T_FIN + 1.0


def fotograma(t):
    f = int(t * FPS)
    if t < T_COMP:                                   # comparativa de tamano, todos de frente y x2 como en combate
        im = Image.new("RGBA", (W, H), (28, 26, 40, 255))
        d = ImageDraw.Draw(im)
        d.line([0, 300, W, 300], fill=(90, 90, 120, 255))
        fila = [("Mudkip", mud[(f // 2) % len(mud)], 60), ("Mawile\\noriginal", maw_of[(f // 4) % len(maw_of)], 170),
                ("Mawile fantasma", base_f[(f // 4) % len(base_f)], 320), ("Mega", mega_f[(f // 4) % len(mega_f)], 450)]
        for nom, spr, cx in fila:
            pega(im, spr, (cx, 300))
            d.text((cx - 30, 310), nom.replace("\\n", " "), font=FONTP, fill=(255, 255, 255, 255))
        d.text((10, 8), "Comparativa de tamano en combate (cuadros x2)", font=FONTP, fill=(255, 255, 255, 255))
        return im
    im = escena.copy()
    tt = t - T_COMP
    rival = mud[(f // 2) % len(mud)]
    k_tinte = 0.0
    dxr = 0
    if T_FX + 5 * 0.16 <= t < T_FX + 5 * 0.16 + 0.35:        # el rival se sacude al cerrarse las mandibulas
        dxr = int(4 * math.sin(t * 60))
    pega(im, rival, PIES_R, dx=dxr)
    # el jugador
    if t < T_ENTRA:
        pass
    elif t < T_MEGA:
        e = t - T_ENTRA
        spr = base_e[int(t / 0.12) % len(base_e)]
        if e < 0.5:
            pega(im, blanco(spr, 1 - e / 0.5), PIES_J, alfa=e / 0.5)
        else:
            pega(im, spr, PIES_J)
    else:
        m = t - T_MEGA
        sb = base_e[int(t / 0.12) % len(base_e)]
        sm = mega_e[int(t / 0.12) % len(mega_e)]
        if m < 0.9:
            pega(im, blanco(sb, min(m / 0.9, 1.0)), PIES_J)
        elif m < 1.4:
            pega(im, blanco(sm, 1 - (m - 0.9) / 0.5), PIES_J)
        else:
            pega(im, sm, PIES_J)
        if 0.6 < m < 1.2:                                     # el destello de la megaevolucion
            d = ImageDraw.Draw(im, "RGBA")
            r = int(40 + 360 * (m - 0.6) / 0.6)
            d.ellipse([PIES_J[0] - r, PIES_J[1] - 100 - r, PIES_J[0] + r, PIES_J[1] - 100 + r], outline=(255, 230, 255, int(255 * (1.2 - m) / 0.6)), width=8)
    # el efecto de las mandibulas, centrado en el rival
    if T_FX <= t < T_FX_FIN:
        i = min(int((t - T_FX) / 0.16), 7)
        e = fx[i]
        im.alpha_composite(e, (int(PIES_R[0] - e.width / 2), int(PIES_R[1] - rival.height / 2 - e.height / 2)))
    # cadenas y tinte violeta del rival tras la mordida (queda un resplandor)
    if t >= T_FX_FIN:
        d = ImageDraw.Draw(im, "RGBA")
        cx, cy = PIES_R[0], PIES_R[1] - rival.height // 2
        for k in range(6):
            a = 2 * math.pi * k / 6 + t * 0.6
            d.ellipse([cx + 40 * math.cos(a) - 2, cy + 22 * math.sin(a) - 2, cx + 40 * math.cos(a) + 2, cy + 22 * math.sin(a) + 2], fill=(200, 120, 255, 200))
    # las llamitas que se llevan el 4 %
    pct = 1.0
    if t >= T_DRENA:
        pct = 1.0 - 0.04 * min((t - T_DRENA) / 1.2, 1.0)
        if t < T_DRENA + 2.0:
            d = ImageDraw.Draw(im, "RGBA")
            cx, cy = PIES_R[0], PIES_R[1] - rival.height // 2
            for k in range(7):
                p = ((t - T_DRENA) * 0.7 + k / 7.0) % 1.0
                x = cx - 30 + k * 10 + 6 * math.sin(p * 9 + k)
                y = cy + 20 - p * 110
                d.ellipse([x - 4, y - 5, x + 4, y + 5], fill=(190, 110, 255, int(255 * (1 - p))))
    barra(im, pct)
    # textos y cartelitos
    if tt < 1.2:
        texto(im, "¡Un Mudkip salvaje apareció!")
    elif t < T_HAB1:
        texto(im, "¡Adelante, Mawile!")
    elif t < T_MEGA:
        aviso(im, "Mawile", "Presa Fantasma", (t - T_HAB1) / 0.3)
        texto(im, "Mudkip solo podrá cambiar a Pokémon Fantasma.", "(huir tampoco es posible)")
    elif t < T_MEGA_FIN:
        texto(im, "¡Mawile ha megaevolucionado!")
    elif t < T_FX_FIN + 0.6:
        aviso(im, "Mawile", "Presa Espectro", (t - T_MEGA_FIN) / 0.3)
        texto(im, "¡Dos mandíbulas se cierran sobre Mudkip!")
    elif t < T_DRENA:
        texto(im, "¡Mudkip no puede huir ni cambiarse! Tampoco podrá curarse.")
    else:
        texto(im, "¡Mudkip sufre por la Presa Espectro!", "-4 % de sus PS al final de cada turno")
    return im


cmd = [imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W * ESC, H * ESC), "-r", str(FPS), "-i", "-",
       "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "medium", SALIDA]
p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
fotos = {int(T_COMP * FPS) - 2: "1_comparativa", int((T_HAB1 - 0.2) * FPS): "2_mawile_base", int((T_MEGA_FIN - 0.2) * FPS): "3_mega",
         int((T_FX + 0.16 * 4.5) * FPS): "4_mandibulas", int((T_DRENA + 1.4) * FPS): "5_drenaje"}
for i in range(int(TOTAL * FPS)):
    im = fotograma(i / FPS).convert("RGB").resize((W * ESC, H * ESC), Image.NEAREST)
    p.stdin.write(im.tobytes())
    if i in fotos:
        im.save(SALIDA.replace(".mp4", "_%s.png" % fotos[i]))
p.stdin.close(); p.wait()
print("video", SALIDA, "%.1f s" % TOTAL)
