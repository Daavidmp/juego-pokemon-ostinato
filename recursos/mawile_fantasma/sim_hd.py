"""Simula, SIN abrir el juego, un combate de Pokemon Ostinato (pantalla de 1920x1080 de 016_CombateHD) con las dos formas del Mawile fantasma, con las medidas del motor:
tus Pokemon x3 los de Anil (cortados por abajo en el borde, pies en 760), el rival x2 de su bitmap (que ya va x2) sobre el suelo del fondo (pies en 1010,576), fondo real de combate,
banda de mensajes y fichas reales de Graphics/UI/Ostinato/Combate. Los Mawile son de la rejilla NATIVA (1 pixel de arte = 1 px del cuadro) y se pintan a x2 (tuyos) / x1 (rival): hace falta un ajuste del motor (033 y 016) para esa escala.
  python3 sim_hd.py <carpeta del juego> <salida.mp4> [--fondo nombre]
"""
import math
import os
import subprocess
import sys

import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont

JUEGO, SALIDA = sys.argv[1], sys.argv[2]
FONDO = sys.argv[sys.argv.index("--fondo") + 1] if "--fondo" in sys.argv else "laboratorio_bg"
AQUI = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(JUEGO, "Graphics")
FPS, W, H = 30, 1920, 1080
UI = os.path.join(G, "UI", "Ostinato", "Combate")


def rgba(p):
    return Image.open(p).convert("RGBA")


def frames(d, n):
    return [rgba(os.path.join(AQUI, d, "frames", "frame_%d.png" % i)) for i in range(n)]


def tira(p, cuadro):
    t = rgba(p)
    return [t.crop((i * cuadro, 0, (i + 1) * cuadro, t.height)) for i in range(t.width // cuadro)]


def ampl(im, k):
    return im.resize((int(im.width * k), int(im.height * k)), Image.NEAREST)


# escalas del motor: los Anil van a x2 (033) y luego x3 (tuyos) / x2 (rival); los Mawile de rejilla nativa se pintarian a x2 (tuyos) / x1 (rival): 1 pixel de arte = 2 o 1 px de pantalla
base_e = [ampl(f, 2) for f in frames("n_base_espaldas", 8)]
mega_e = [ampl(f, 2) for f in frames("n_mega_espaldas", 6)]
base_f = [ampl(f, 1) for f in frames("n_base_frente", 8)]
mega_f = [ampl(f, 1) for f in frames("n_mega_frente", 6)]
fx = [ampl(f, 2) for f in frames("n_efecto", 8)]
mud = [ampl(f, 4) for f in tira(os.path.join(G, "Pokemon", "Animados", "Front", "MUDKIP.png"), 49)]
maw_o_e = [ampl(f, 6) for f in tira(os.path.join(G, "Pokemon", "Animados", "Back", "MAWILE.png"), 82)]
maw_o_f = [ampl(f, 4) for f in tira(os.path.join(G, "Pokemon", "Animados", "Front", "MAWILE.png"), 80)]
fondo = rgba(os.path.join(G, "Battlebacks", FONDO + ".png")).resize((W, H), Image.NEAREST)
banda = rgba(os.path.join(UI, "banda_mensaje.png"))
ficha_r = rgba(os.path.join(UI, "ficha_rival.png"))
ficha_p = rgba(os.path.join(UI, "ficha_propia.png"))
F = lambda n, s: ImageFont.truetype(os.path.join(JUEGO, "Fonts", n + ".ttf"), s)  # noqa: E731
FT, FN, FE = F("OstTitulo", 40), F("OstNombre", 34), F("OstEtiqueta", 46)
PROPIO, RIVAL = (760, H), (1010, 576)


def pega(im, spr, pies, alfa=1.0, dx=0, dy=0):
    s = spr
    if alfa < 1.0:
        a = s.getchannel("A").point(lambda v: int(v * alfa)); s = s.copy(); s.putalpha(a)
    im.alpha_composite(s, (int(pies[0] - s.width / 2 + dx), int(pies[1] - s.height + dy)))


def blanco(spr, k):
    a = np.array(spr).astype(float)
    a[..., :3] = a[..., :3] * (1 - k) + 255 * k
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def mensaje(im, txt, sub=None):
    im.alpha_composite(banda, (0, H - 144))
    d = ImageDraw.Draw(im, "RGBA")
    d.text((96, H - 144 + 38), txt, font=FE, fill=(255, 255, 255, 255))
    if sub:
        d.text((96, H - 144 + 94), sub, font=F("OstEtiqueta", 30), fill=(200, 190, 235, 255))


def fichas(im, pct, nombre_r="Mudkip", nombre_p="Mawile"):
    im.alpha_composite(ficha_r, (1380, 40))
    d = ImageDraw.Draw(im, "RGBA")
    d.text((1420, 52), nombre_r, font=FN, fill=(35, 35, 35, 255))
    d.rectangle([1500, 106, 1500 + int(262 * pct), 118], fill=(80, 210, 110, 255) if pct > 0.5 else (240, 200, 60, 255))
    im.alpha_composite(ficha_p, (1300, 700))
    d.text((1340, 712), nombre_p, font=FN, fill=(35, 35, 35, 255))


banda_propia = rgba(os.path.join(UI, "banda_propia.png"))
F_AVISO = F("OstTitulo", 40)


def aviso_real(im, nombre, ini, fin):
    """el aviso de habilidad de 016 (AbilitySplashBar, tu lado): banda blanca con el borde inclinado en (-24, 814), solo el nombre; entra por la izquierda y sale igual"""
    t = TIEMPO_ACTUAL[0]
    if not (ini <= t < fin):
        return
    k = min((t - ini) / 0.35, 1.0)
    sale = max(0.0, (t - (fin - 0.3)) / 0.3)
    entra = 1 - (1 - k) ** 3
    x = int(-24 - (banda_propia.width + 60) * (1 - entra) - (banda_propia.width + 60) * (sale ** 2))
    im.alpha_composite(banda_propia, (x, 814))
    ImageDraw.Draw(im, "RGBA").text((x + 88, 814 + 70), nombre, font=F_AVISO, fill=(35, 35, 35, 255), anchor="ls")


TIEMPO_ACTUAL = [0.0]


def aviso(im, nombre, hab, k):
    d = ImageDraw.Draw(im, "RGBA")
    x = int(-640 + 660 * min(k, 1.0))
    d.rectangle([x, 220, x + 620, 320], fill=(24, 16, 44, 235), outline=(190, 150, 255, 255), width=3)
    d.text((x + 24, 228), nombre + " - " + hab, font=FT, fill=(255, 215, 255, 255))
    d.text((x + 24, 272), "ha activado su habilidad", font=F("OstEtiqueta", 28), fill=(200, 190, 235, 255))


# ---------------------------------------------------------------------------------------------
# PRESA ESPECTRO a pantalla completa: se dibuja en una rejilla de 320x180 (cada pixel = 6 px de pantalla, como el resto del pixel art) y se sube a 1920x1080.
#   0.00-0.55  la pantalla se oscurece en violeta; dos cabezas-jaula de hierro entran por los DOS LADOS, con su estela de fuego y lineas de velocidad
#   0.55-0.62  CHOQUE: destello, las dos mandibulas cerradas llenan la pantalla (el cuadro de la mordida, a x2), onda de choque y la pantalla tiembla
#   0.62-1.15  la mordida estalla en llamas y cadenas (cuadros siguientes, a x2)
#   1.15-1.80  la oscuridad se aclara y vuelve el combate (SIN titulo propio ni cadenas que se queden: la habilidad se anuncia con el aviso de siempre)
# ---------------------------------------------------------------------------------------------
NW, NH, NK = 320, 180, 6
fxn = [rgba(os.path.join(AQUI, "n_efecto", "frames", "frame_%d.png" % i)) for i in range(8)]
b2 = fxn[2].getbbox()
CABEZA = fxn[2].crop(b2)                       # cabeza con la mandibula abierta y la estela de fuego, mirando a la derecha
CABEZA_I, CABEZA_D = CABEZA, CABEZA.transpose(Image.FLIP_LEFT_RIGHT)


def ease_in(k):
    return k * k * k


def ease_out(k):
    return 1 - (1 - k) ** 3


def pega_n(cv, spr, cx, cy, alfa=1.0, k=1):
    s = spr if k == 1 else spr.resize((spr.width * k, spr.height * k), Image.NEAREST)
    if alfa < 1.0:
        a = s.getchannel("A").point(lambda v: int(v * alfa)); s = s.copy(); s.putalpha(a)
    cv.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))


F_GRANDE = F("OstTitulo", 190)
F_SUB = F("OstEtiqueta", 56)


def cine_habilidad(e):
    """e = segundos desde que empieza. Devuelve (capa 1920x1080 RGBA, (dx, dy) de temblor en px de pantalla)."""
    cv = Image.new("RGBA", (NW, NH), (0, 0, 0, 0))
    d = ImageDraw.Draw(cv)
    sac = (0, 0)
    t_imp, t_fin_imp, t_estalla = 0.55, 0.62, 1.15
    # oscuridad violeta (se aplica a toda la pantalla)
    osc = min(e / 0.25, 1.0) * 175
    if e > 1.3:
        osc *= max(0.0, 1 - (e - 1.3) / 0.5)
    cv.alpha_composite(Image.new("RGBA", (NW, NH), (14, 4, 32, int(osc))))
    if e < t_imp:
        k = ease_in(e / t_imp)
        meta = NW // 2 + 6                               # los hocicos se juntan en el centro (algo solapados)
        xi = -CABEZA.width / 2 + (meta - CABEZA.width / 2 + CABEZA.width / 2) * k
        cy = 84
        xl = -CABEZA.width / 2 + (NW / 2 - 4 + CABEZA.width / 2 - 0) * k - 0
        xl = -CABEZA.width / 2 + ((NW / 2 + 6 - CABEZA.width / 2) + CABEZA.width / 2) * k
        xr = NW - xl
        # lineas de velocidad: violetas y finas, mas largas cuanto mas rapido
        for j in range(9):
            y = 20 + j * 17 + (j * 7) % 9
            long_ = int(18 + 70 * k + (j * 13) % 22)
            col = (176, 110, 255, int(120 * k))
            d.line([0, y, long_, y], fill=col)
            d.line([NW - long_, y, NW, y], fill=col)
        pega_n(cv, CABEZA_I, xl, cy)
        pega_n(cv, CABEZA_D, xr, cy)
        sac = (int(2 * k * math.sin(e * 90)), int(1 * k * math.cos(e * 70)))
    elif e < t_estalla:
        m = e - t_imp
        if m < 0.07:                                      # el choque: la mordida llena la pantalla
            pega_n(cv, fxn[4], NW // 2, NH // 2, k=2)
        elif m < 0.22:
            pega_n(cv, fxn[4], NW // 2, NH // 2, k=2, alfa=1 - (m - 0.07) / 0.15 * 0.4)
            pega_n(cv, fxn[5], NW // 2, NH // 2, k=2, alfa=(m - 0.07) / 0.15)
        elif m < 0.40:
            pega_n(cv, fxn[5], NW // 2, NH // 2, k=2, alfa=1 - (m - 0.22) / 0.18)
            pega_n(cv, fxn[6], NW // 2, NH // 2, k=2, alfa=(m - 0.22) / 0.18)
        else:
            pega_n(cv, fxn[6], NW // 2, NH // 2, k=2, alfa=max(0.0, 1 - (m - 0.40) / 0.2))
        r = int(12 + 240 * min(m / 0.35, 1.0))            # onda de choque
        if m < 0.35:
            d.ellipse([NW // 2 - r, NH // 2 - r * 0.6, NW // 2 + r, NH // 2 + r * 0.6], outline=(255, 235, 255, int(255 * (1 - m / 0.35))), width=3)
        sac = (int(5 * math.sin(m * 140) * (1 - m / 0.6)), int(4 * math.cos(m * 120) * (1 - m / 0.6)))
    # destello blanco-violeta en el choque
    flash = 0.0
    if t_imp <= e < t_imp + 0.14:
        flash = 1 - (e - t_imp) / 0.14
    capa = cv.resize((NW * NK, NH * NK), Image.NEAREST)
    if flash > 0:
        capa.alpha_composite(Image.new("RGBA", (W, H), (255, 240, 255, int(235 * flash))))
    return capa, (sac[0] * NK, sac[1] * NK)


CADENAS = ampl(fxn[7], 3)


T_COMP = 4.0
T_ENTRA = T_COMP + 1.4
T_HAB1 = T_ENTRA + 1.4
T_MEGA = T_HAB1 + 2.8
T_MEGA_FIN = T_MEGA + 2.0
T_FX = T_MEGA_FIN + 1.2
D_FX = 1.9                       # la animacion de Presa Espectro a pantalla completa
T_FX_FIN = T_FX + D_FX
T_TXT = T_FX_FIN + 0.1
T_DRENA = T_TXT + 2.2
T_FIN = T_DRENA + 3.6
TOTAL = T_FIN + 1.0


def fotograma(t):
    f = int(t * FPS)
    TIEMPO_ACTUAL[0] = t
    if t < T_COMP:
        im = Image.new("RGBA", (W, H), (28, 26, 40, 255))
        d = ImageDraw.Draw(im)
        d.line([0, 960, W, 960], fill=(90, 90, 120, 255))
        fila = [("Mudkip", mud[(f // 2) % len(mud)], 150), ("Mawile original", maw_o_f[(f // 4) % len(maw_o_f)], 520),
                ("Mawile fantasma", base_f[(f // 4) % len(base_f)], 960), ("Mega", mega_f[(f // 4) % len(mega_f)], 1500)]
        for nom, spr, cx in fila:
            pega(im, spr, (cx, 950))
            d.text((cx - 130, 975), nom, font=FT, fill=(255, 255, 255, 255))
        d.text((30, 20), "Tamano en combate al ser rival (x2 del bitmap del juego)", font=FT, fill=(255, 255, 255, 255))
        return im
    im = fondo.copy()
    tt = t - T_COMP
    rival = mud[(f // 2) % len(mud)]
    dxr = int(10 * math.sin(t * 60)) if T_FX + 5 * 0.16 <= t < T_FX + 5 * 0.16 + 0.35 else 0
    pega(im, rival, RIVAL, dx=dxr)
    if t >= T_ENTRA:
        if t < T_MEGA:
            e = t - T_ENTRA
            spr = base_e[int(t / 0.12) % len(base_e)]
            pega(im, blanco(spr, 1 - e / 0.5) if e < 0.5 else spr, PROPIO, alfa=min(e / 0.5, 1.0))
        else:
            m = t - T_MEGA
            sb = base_e[int(t / 0.12) % len(base_e)]
            sm = mega_e[int(t / 0.12) % len(mega_e)]
            if m < 0.9:
                pega(im, blanco(sb, min(m / 0.9, 1.0)), PROPIO)
            elif m < 1.4:
                pega(im, blanco(sm, 1 - (m - 0.9) / 0.5), PROPIO)
            else:
                pega(im, sm, PROPIO)
            if 0.6 < m < 1.2:
                d = ImageDraw.Draw(im, "RGBA")
                r = int(100 + 900 * (m - 0.6) / 0.6)
                d.ellipse([PROPIO[0] - r, 800 - r, PROPIO[0] + r, 800 + r], outline=(255, 230, 255, int(255 * (1.2 - m) / 0.6)), width=14)
    pct = 1.0
    if t >= T_DRENA:
        pct = 1.0 - 0.04 * min((t - T_DRENA) / 1.2, 1.0)
        if t < T_DRENA + 2.0:
            d = ImageDraw.Draw(im, "RGBA")
            cx, cy = RIVAL[0], RIVAL[1] - rival.height // 2
            for k in range(8):
                p = ((t - T_DRENA) * 0.7 + k / 8.0) % 1.0
                x = cx - 90 + k * 26 + 14 * math.sin(p * 9 + k)
                y = cy + 80 - p * 340
                d.ellipse([x - 9, y - 12, x + 9, y + 12], fill=(190, 110, 255, int(255 * (1 - p))))
    if t >= T_ENTRA:
        fichas(im, pct)
    if tt < 1.4:
        mensaje(im, "¡Un Mudkip salvaje apareció!")
    elif t < T_HAB1:
        mensaje(im, "¡Adelante, Mawile!")
    elif t < T_MEGA:
        mensaje(im, "Mudkip solo podrá cambiar a Pokémon Fantasma.", "Huir tampoco es posible.")
    elif t < T_MEGA_FIN:
        mensaje(im, "¡Mawile ha megaevolucionado!")
    elif t < T_TXT:
        mensaje(im, "¡Dos mandíbulas se cierran sobre Mudkip!")
    elif t < T_DRENA:
        mensaje(im, "¡Mudkip no puede huir ni cambiarse! Tampoco podrá curarse.")
    else:
        mensaje(im, "¡Mudkip sufre por la Presa Espectro!", "-4 % de sus PS al final de cada turno")
    if T_FX <= t < T_FX_FIN:                                        # Presa Espectro a pantalla completa, por encima de todo
        capa, (sx, sy) = cine_habilidad(t - T_FX)
        im.alpha_composite(capa)
        if sx or sy:
            from PIL import ImageChops
            im = ImageChops.offset(im, sx, sy)
    if t >= T_COMP:                                                  # el aviso de habilidad de siempre, por encima de todo
        aviso_real(im, "Presa Fantasma", T_HAB1 - 0.4, T_MEGA - 0.5)
        aviso_real(im, "Presa Espectro", T_FX - 0.45, T_FX_FIN + 1.7)
    return im


cmd = [imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-",
       "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17", "-preset", "medium", SALIDA]
p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
fotos = {int(T_COMP * FPS) - 2: "1_comparativa", int((T_HAB1 - 0.2) * FPS): "2_mawile_base", int((T_MEGA_FIN - 0.2) * FPS): "3_mega",
         int((T_FX + 0.16 * 4.5) * FPS): "4_mandibulas", int((T_DRENA + 1.4) * FPS): "5_drenaje"}
for i in range(int(TOTAL * FPS)):
    im = fotograma(i / FPS).convert("RGB")
    p.stdin.write(im.tobytes())
    if i in fotos:
        im.save(SALIDA.replace(".mp4", "_%s.png" % fotos[i]))
p.stdin.close(); p.wait()
print("video", SALIDA, "%.1f s" % TOTAL)
