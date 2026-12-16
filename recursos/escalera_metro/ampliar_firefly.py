"""Material para AMPLIAR el mapa 45 «Escalera metro Sonaja» con un sitio nuevo a la derecha del todo (una escalera que BAJA al metro) y
mejorar los planos de pared (el esquema del metro que hay colgado).

  python3 ampliar_firefly.py <carpeta del juego> <carpeta de salida>

El mapa de ahora: 25x14 casillas (800x448, 32 px por casilla), en Z (entras por abajo a la izquierda, rellano con pared, sales por la escalera de
arriba a la derecha). Pasa a 33x14 (1056x448, 2,36:1 = casi 21:9): el rellano sigue 12 casillas al este y acaba en una escalera que baja
(casillas 28-31, filas 9-13, hacia abajo de la pantalla, como la de la izquierda pero al reves). Pared: lamparas, un plano del metro mas
grande donde estaba (11-13) y otro nuevo (23-25), el cartel del metro encima de la escalera nueva.

Sale:
  0_mapa_actual_800x448.png      el mapa de ahora
  1_base_para_firefly.png        1056x448: lo de ahora a la izquierda y lo nuevo TRANSPARENTE (relleno generativo)
  2_mascara.png                  blanco = se pinta (x >= 640, filas 4-13; y todo x >= 672)
  3_plano_a_escala_33x14.png     el plano de casillas completo con lo nuevo (imagen de estructura)
  4_ref_estilo_pared.png         recorte de la pared con sus lamparas y carteles (estilo y textura)
  5_ref_plano_de_pared_actual.png el plano del metro de ahora, ampliado x4, para que lo mejore
"""
import os
import subprocess
import sys

from PIL import Image, ImageDraw

JUEGO, SALIDA = sys.argv[1], sys.argv[2]
AQUI = os.path.dirname(os.path.abspath(__file__))
os.makedirs(SALIDA, exist_ok=True)
T, W0, W1, H = 32, 25, 33, 14

actual = os.path.join(SALIDA, "0_mapa_actual_800x448.png")
subprocess.run([sys.executable, os.path.join(AQUI, "..", "ciudad_mejoras", "dibuja_mapa.py"), JUEGO, "45", actual, "--sin-eventos"],
               check=True, capture_output=True)
mapa = Image.open(actual).convert("RGBA")
assert mapa.size == (W0 * T, H * T), mapa.size

# 1 y 2: base con hueco y mascara
base = Image.new("RGBA", (W1 * T, H * T), (0, 0, 0, 0))
base.paste(mapa.crop((0, 0, 21 * T, H * T)), (0, 0))        # hasta el borde de la escalera de salida (x 20 incluido)
hueco = Image.new("RGBA", (T, (H - 4) * T), (0, 0, 0, 0))
base.paste(hueco, (20 * T, 4 * T))                          # la columna 20 desde la fila 4: ahi se abre el rellano hacia el este
base.save(os.path.join(SALIDA, "1_base_para_firefly.png"))
m = Image.new("L", (W1 * T, H * T), 0)
d = ImageDraw.Draw(m)
d.rectangle([20 * T, 4 * T, W1 * T, H * T], fill=255)
d.rectangle([21 * T, 0, W1 * T, H * T], fill=255)
m.save(os.path.join(SALIDA, "2_mascara.png"))

# 3: el plano (colores medidos del plano de siempre)
plano0 = Image.open(os.path.join(AQUI, "plano_escalera_25x14.png")).convert("RGB")
C = dict(muro=(86, 84, 92), lampara=(255, 222, 80), plano=(60, 150, 220), suelo=(160, 158, 150), baranda=(120, 128, 140),
         escalera=(196, 196, 188), flecha=(255, 255, 255), vacio=(12, 10, 14), cartel=(255, 140, 30), raya=(130, 130, 122))
plano = Image.new("RGB", (W1 * T, H * T), C["vacio"])
plano.paste(plano0.crop((0, 0, 20 * T, H * T)), (0, 0))      # lo de siempre, hasta la columna 19
dp = ImageDraw.Draw(plano)


def cas(x0, y0, x1, y1, color, rej=False):
    dp.rectangle([x0 * T, y0 * T, (x1 + 1) * T - 1, (y1 + 1) * T - 1], fill=color)
    if rej:
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                dp.rectangle([x * T, y * T, (x + 1) * T - 1, (y + 1) * T - 1], outline=C["raya"])


cas(11, 5, 13, 5, C["plano"])                                # el plano del metro de ahora, mas grande (era 11-12)
cas(14, 5, 14, 5, C["lampara"])                              # la lampara que estaba en 14 sigue
cas(20, 5, 31, 5, C["muro"])                                 # la pared sigue al este
cas(21, 5, 21, 5, C["lampara"])
cas(23, 5, 25, 5, C["plano"])                                # plano del metro nuevo
cas(27, 5, 27, 5, C["lampara"])
cas(29, 5, 30, 5, C["cartel"])                               # cartel del metro (circulo), sin texto
cas(20, 6, 31, 8, C["suelo"], True)                          # el rellano sigue 12 casillas
cas(20, 9, 26, 9, C["baranda"])                              # barandilla sobre el vacio
cas(27, 9, 27, 13, C["baranda"])                             # barandilla oeste de la escalera nueva
cas(32, 9, 32, 13, C["baranda"])                             # barandilla este
cas(28, 9, 31, 13, C["escalera"])                            # la escalera que BAJA (4 de ancho como la de la izquierda)
for y in range(9, 14):
    dp.line([28 * T, y * T + 8, 32 * T, y * T + 8], fill=(150, 150, 142), width=3)
    dp.line([28 * T, y * T + 20, 32 * T, y * T + 20], fill=(150, 150, 142), width=3)
dp.polygon([(29 * T + 4, 10 * T + 4), (31 * T - 4, 10 * T + 4), (30 * T, 11 * T + 24)], fill=C["flecha"])   # flecha hacia ABAJO
cas(28, 12, 31, 12, (96, 96, 96))
cas(28, 13, 31, 13, (20, 18, 30))                            # se pierde en la oscuridad
plano.save(os.path.join(SALIDA, "3_plano_a_escala_33x14.png"))

# 4 y 5: referencias
mapa.crop((96, 112, 520, 200)).resize((424 * 2, 88 * 2), Image.NEAREST).save(os.path.join(SALIDA, "4_ref_estilo_pared.png"))
mapa.crop((346, 128, 420, 182)).resize((74 * 4, 54 * 4), Image.NEAREST).save(os.path.join(SALIDA, "5_ref_plano_de_pared_actual.png"))
print("listo en", SALIDA)
