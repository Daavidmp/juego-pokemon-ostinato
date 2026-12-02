"""Limpieza del gimnasio discoteca (mapa 20): restos de la imagen original que se ven mal.

  python3 limpia_sala.py <carpeta del juego> <salida> [--escribir]

- Pared de la derecha: un rayo de luz pintado en diagonal (las luces ya las pone 039_Discoteca). Pared de arriba a la
  izquierda: una mancha. Se dejan de un color por fila, el de la parte limpia de esa fila.
- Suelo bajo la barra: un estampado repetido («rlc») de la imagen de Gemini. Se cambia por suelo limpio de otra zona.
- Tarima: grietas, parches oscuros donde estaban las bases de los focos viejos y el borde mellado. Se rellenan con el
  color de cada fila de tablas.
Se trabaja sobre la capa 0 tal y como está en el juego. Cada casilla que cambia: si su tile solo lo usa ella, se
redibuja el tile; si lo comparten otras, se añade un tile nuevo con el mismo paso, prioridad y terreno.
Sin --escribir deja antes.png, despues.png y diferencias.png en <salida>.
"""
import os
import shutil
import sys
import time
from collections import Counter

import numpy as np
from PIL import Image

sys.path.insert(0, "/mnt/c/Users/david.martinez/pkmn-devkit")
from devkit.rxdata import marshal  # noqa: E402

JUEGO, SALIDA = sys.argv[1], sys.argv[2]
ESCRIBIR = "--escribir" in sys.argv
DATA = os.path.join(JUEGO, "Data")
TS_ID, MAPA = 51, 20
TS_PNG = os.path.join(JUEGO, "Graphics", "Tilesets", "Gimnasio_Discoteca.png")
os.makedirs(SALIDA, exist_ok=True)

mapa = marshal.load_file(os.path.join(DATA, "Map%03d.rxdata" % MAPA))
tilesets = marshal.load_file(os.path.join(DATA, "Tilesets.rxdata"))
ts = tilesets[TS_ID]
hoja = np.array(Image.open(TS_PNG).convert("RGBA"))
d = mapa["data"]
W, H = d.xsize, d.ysize
v = d.values


def tile_img(t):
    i = t - 384
    return hoja[(i // 8) * 32:(i // 8) * 32 + 32, (i % 8) * 32:(i % 8) * 32 + 32]


capa0 = np.zeros((H * 32, W * 32, 4), np.uint8)
for y in range(H):
    for x in range(W):
        t = v[x + y * W]
        if t >= 384:
            capa0[y * 32:y * 32 + 32, x * 32:x * 32 + 32] = tile_img(t)
antes = capa0.copy()
img = capa0[..., :3].astype(int)            # se edita esto


def moda(px):
    return np.array(Counter(map(tuple, px.reshape(-1, 3))).most_common(1)[0][0])


def pared_lisa(x0, x1, y0, y1, ref, umbral=40):
    """Cada fila de la zona, al color más común de sus columnas de referencia (solo los pixeles parecidos a él)."""
    for y in range(y0, y1):
        c = moda(img[y, ref[0]:ref[1]])
        fila = img[y, x0:x1]
        cerca = np.abs(fila - c).sum(1) < umbral
        fila[cerca] = c


def tablas(x0, x1, y0, y1, fx0, fx1):
    """Dentro del rectángulo, cada pixel que no es el color de su fila de tablas (moda en fx0-fx1) pasa a serlo."""
    for y in range(y0, y1):
        c = moda(img[y, fx0:fx1])
        img[y, x0:x1] = c


# 1. pared de la derecha (rayo en diagonal) y mancha de la izquierda
pared_lisa(881, 945, 12, 85, (946, 959))
img[85:98, 881:958] = img[85:98, 804:881]                 # la viga, igual que su tramo limpio de la izquierda
# la parte azul de abajo, de un solo color: el azul claro de sus últimas filas (como al otro lado de la columna)
azul = moda(img[120:128, 885:925])
zona = img[98:129, 881:958]
zona[np.abs(zona - azul).sum(2) < 90] = azul
pared_lisa(20, 100, 40, 86, (146, 168))
# 2. suelo bajo la barra: suelo limpio de debajo del ropero hacia la pista (misma altura de bloque)
fuente = img[630:672, 220:330].copy()                    # suelo limpio entre el ropero y el felpudo
img[576:618, 16:126] = fuente
img[576:618, 126:216] = fuente[:, :90]
# 3. tarima: grietas, parches de las bases viejas y el borde
for r in [(376, 396, 242, 279), (558, 578, 242, 279), (606, 714, 254, 279), (287, 714, 272, 279)]:
    tablas(*r, 287, 714)

capa0[..., :3] = np.clip(img, 0, 255).astype(np.uint8)
dif = np.abs(capa0.astype(int) - antes.astype(int)).sum(2) > 0
Image.fromarray(antes).save(os.path.join(SALIDA, "antes.png"))
Image.fromarray(capa0).save(os.path.join(SALIDA, "despues.png"))
Image.fromarray((dif * 255).astype(np.uint8)).save(os.path.join(SALIDA, "diferencias.png"))

# casillas que cambian
usos = Counter(v[i] for i in range(W * H))
cambios = [(x, y) for y in range(H) for x in range(W) if dif[y * 32:y * 32 + 32, x * 32:x * 32 + 32].any()]
pas, pri, ter = ts["passages"], ts["priorities"], ts["terrain_tags"]
nuevos = 0
for x, y in cambios:
    t = v[x + y * W]
    cel = capa0[y * 32:y * 32 + 32, x * 32:x * 32 + 32]
    if usos[t] == 1:
        tile_img(t)[:] = cel
    else:
        n = len(pas.values)
        i = n - 384
        if (i // 8 + 1) * 32 > hoja.shape[0]:
            hoja = np.concatenate([hoja, np.zeros((32, 256, 4), np.uint8)], 0)
        for tabla in (pas, pri, ter):
            tabla.values.append(tabla.values[t])
            tabla.xsize = len(tabla.values)
        tile_img(n)[:] = cel
        v[x + y * W] = n
        usos[t] -= 1
        nuevos += 1
print(f"{len(cambios)} casillas cambian, {nuevos} tiles nuevos; hoja {hoja.shape[1]}x{hoja.shape[0]}")

if ESCRIBIR:
    copia = os.path.join(os.path.dirname(os.path.abspath(__file__)), "copias", time.strftime("%Y%m%d_%H%M%S"))
    os.makedirs(copia, exist_ok=True)
    for f in (os.path.join(DATA, "Map%03d.rxdata" % MAPA), os.path.join(DATA, "Tilesets.rxdata"), TS_PNG):
        shutil.copy(f, copia)
    Image.fromarray(hoja).save(TS_PNG)
    marshal.dump_file(os.path.join(DATA, "Map%03d.rxdata" % MAPA), mapa)
    marshal.dump_file(os.path.join(DATA, "Tilesets.rxdata"), tilesets)
    print("escrito; copia en", copia)
