"""Material para Firefly del MAPA DEL METRO DE SONAJA (el que se alcanza por la escalera nueva que baja del mapa 45).

  python3 preparar_firefly.py <carpeta de salida>

Mapa de 35x15 casillas (32 px; a 48 px por casilla = 1680x720; 7:3 = 21:9 EXACTO). Un anden con la pared arriba (lamparas, dos planos del metro y el cartel de la
estacion), dos columnas y tres bancos, la linea amarilla del borde, una VIA VACIA de 3 filas (el tren NO se dibuja: se animara encima, por plugin) que entra y
sale por dos bocas de tunel, y la pared del otro lado. La escalera que baja desde el mapa 45 llega arriba a la derecha (casillas 28-31, filas 0-3).

Sale: plano a escala (la imagen de estructura), recortes de estilo (de la imagen buena del mapa 45) y los prompts.
"""
import os
import sys

from PIL import Image, ImageDraw

SALIDA = sys.argv[1]
AQUI = os.path.dirname(os.path.abspath(__file__))
os.makedirs(SALIDA, exist_ok=True)
T, W, H = 32, 35, 15
C = dict(muro=(86, 84, 92), lampara=(255, 222, 80), plano=(60, 150, 220), cartel=(255, 140, 30), suelo=(160, 158, 150), raya=(130, 130, 122),
         amarilla=(232, 196, 40), banco=(170, 110, 50), columna=(120, 108, 98), balasto=(44, 40, 38), carril=(170, 170, 180), traviesa=(110, 75, 40),
         escalera=(196, 196, 188), baranda=(120, 128, 140), vacio=(12, 10, 14), flecha=(255, 255, 255), boca=(0, 0, 0))
im = Image.new("RGB", (W * T, H * T), C["vacio"])
d = ImageDraw.Draw(im)


def cas(x0, y0, x1, y1, color, rej=False):
    d.rectangle([x0 * T, y0 * T, (x1 + 1) * T - 1, (y1 + 1) * T - 1], fill=color)
    if rej:
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                d.rectangle([x * T, y * T, (x + 1) * T - 1, (y + 1) * T - 1], outline=C["raya"])


cas(0, 0, 34, 2, C["muro"])                                       # pared norte (3 filas)
for x in (2, 9, 14, 21, 26):
    cas(x, 1, x, 1, C["lampara"])
cas(4, 1, 6, 1, C["plano"])                                       # planos del metro
cas(23, 1, 25, 1, C["plano"])
cas(15, 0, 19, 1, C["cartel"])                                    # EL CARTEL de la estacion (placa grande, sin letras)
cas(0, 3, 34, 7, C["suelo"], True)                                # anden (filas 3-7)
# la escalera que baja del mapa 45: abre la pared arriba a la derecha (28-31, filas 0-3), con barandillas
cas(28, 0, 31, 3, C["escalera"])
for y in range(0, 4):
    d.line([28 * T, y * T + 8, 32 * T, y * T + 8], fill=(150, 150, 142), width=3)
    d.line([28 * T, y * T + 20, 32 * T, y * T + 20], fill=(150, 150, 142), width=3)
# (sin flecha: Firefly dibuja el triangulo blanco tal cual; el prompt dice hacia donde va la escalera)
cas(27, 0, 27, 3, C["baranda"])
cas(32, 0, 32, 3, C["baranda"])
for (x0, x1) in ((5, 6), (16, 17), (23, 24)):                     # bancos contra la pared (fila 3)
    cas(x0, 3, x1, 3, C["banco"])
for x in (11, 22):                                                # dos columnas (el fuste en la fila 5, la base en la 6)
    cas(x, 5, x, 6, C["columna"])
cas(0, 8, 34, 8, C["amarilla"])                                   # linea amarilla del borde del anden
cas(0, 9, 34, 11, C["balasto"])                                   # LA VIA (vacia): balasto, 2 carriles y traviesas
for x in range(0, W):
    cas(x, 9, x, 11, C["traviesa"]) if x % 2 == 0 else None
d.rectangle([0, 9 * T + 6, W * T, 9 * T + 12], fill=C["carril"])
d.rectangle([0, 11 * T + 6, W * T, 11 * T + 12], fill=C["carril"])
cas(0, 9, 1, 11, C["boca"])                                       # bocas de tunel a los lados
cas(33, 9, 34, 11, C["boca"])
cas(0, 12, 34, 13, C["muro"])                                     # pared del otro lado de la via
for x in (4, 12, 20, 28):
    cas(x, 12, x, 12, C["lampara"])
cas(0, 14, 34, 14, C["vacio"])
im.save(os.path.join(SALIDA, "3_plano_a_escala_35x15.png"))

# referencias de estilo: de la imagen buena del mapa 45 (48 px por casilla)
fuente = Image.open(os.path.join(AQUI, "..", "escalera_metro", "escalera_nueva_firefly_1584x672.png")).convert("RGB")
fuente.crop((0, 88, 740, 250)).save(os.path.join(SALIDA, "4_ref_estilo_pared_y_lamparas.png"))
fuente.crop((0, 235, 700, 500)).save(os.path.join(SALIDA, "5_ref_estilo_suelo_y_barandilla.png"))
fuente.crop((1080, 112, 1260, 215)).resize((540, 309), Image.NEAREST).save(os.path.join(SALIDA, "6_ref_plano_del_metro.png"))
print("listo en", SALIDA)
