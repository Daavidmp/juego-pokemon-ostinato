"""Monta el mapa 45 «Escalera metro Sonaja» a 33x14 desde la imagen NUEVA de Firefly (1584x672, 48 px por casilla): escalera de salida (15-18),
rellano con dos planos del metro, escalera de la izquierda (3-6) y una escalera nueva que baja a la derecha (28-31, SIN destino todavia: bloqueada).

  python3 montar_nueva.py <imagen de Firefly 1584x672> [--escribir]

Sin --escribir solo prepara y comprueba (escalera_nueva_1056x448.png, paso_nuevo.txt y la comparacion de calidad). Con --escribir escribe el juego (con
copias en copias/<fecha>): EscaleraMetro.png, Tilesets (tileset 59), Map045 (33x14, saltos de salida movidos a 15-18), Map044 (los BajarAlMetro llegan a 15-18),
047_EscaleraMetro.rb, 029_TunelVivo.rb (apliques nuevos) y oscuro_45.png, y compila los plugins. RPG Maker y el juego, CERRADOS.
"""
import copy
import os
import re
import shutil
import subprocess
import sys
import time

from PIL import Image, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "bolas"))
from comun import JUEGO, P, marshal  # noqa: E402
from devkit.rxdata.marshal import Table  # noqa: E402

ORIGEN = sys.argv[1]
ESCRIBIR = "--escribir" in sys.argv
W, H, T = 33, 14, 32

# ---- 1. la imagen a 32 px por casilla: LANCZOS directo desde el original (nada de pasos intermedios)
src = Image.open(ORIGEN).convert("RGB")
assert src.size == (W * 48, H * 48), src.size
shutil.copy(ORIGEN, os.path.join(AQUI, "escalera_nueva_firefly_1584x672.png"))
img = src.resize((W * T, H * T), Image.LANCZOS)
img.save(os.path.join(AQUI, "escalera_nueva_1056x448.png"))

# ---- 2. el paso (comprobado sobre la imagen: suelo filas 5-8; escalera de salida x 15-18 filas 0-4; la de la izquierda x 3-6 filas 9-13)
g = [["#"] * W for _ in range(H)]


def pisa(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            g[y][x] = "."


pisa(15, 0, 18, 4)        # escalera de salida a la calle (fila 0 = la luz)
pisa(0, 5, 32, 8)         # el rellano entero
pisa(3, 9, 6, 13)         # escalera de la izquierda (llegada del tunel, fila 13)
# la escalera nueva (28-31, filas 9-13) baja al metro: BLOQUEADA hasta que exista ese mapa
paso = ["".join(r) for r in g]
open(os.path.join(AQUI, "paso_nuevo.txt"), "w").write("\n".join(paso) + "\n")

# ---- 3. los apliques (centro de cada lampara en la imagen) para 029_TunelVivo y la oscuridad
import numpy as np  # noqa: E402

a = np.array(src).astype(int)
fila = a[100:200]
cal = (fila[..., 0] > 215) & (fila[..., 1] > 170) & (fila[..., 2] < 235) & (fila[..., 0] - fila[..., 2] > 20)
ys, xs = np.where(cal)
orden = np.argsort(xs)
grupos, ult = [], None
for i in orden:
    if ult is None or xs[i] - ult > 40:
        grupos.append([])
    grupos[-1].append((xs[i], ys[i] + 100))
    ult = xs[i]
lamparas = [(round(np.mean([p[0] for p in gr]) * 2 / 3), round(np.mean([p[1] for p in gr]) * 2 / 3)) for gr in grupos if len(gr) > 30]
lamparas = [p for p in lamparas if p[1] < 100]      # los otros dos grupos son los marcos claros de los planos del metro
print("apliques (px del juego):", lamparas)
print("paso nuevo:\n" + "\n".join(paso))
if not ESCRIBIR:
    sys.exit(0)

# ---- 4. copias y escritura
copia = os.path.join(AQUI, "copias", time.strftime("%Y%m%d_%H%M%S"))
os.makedirs(copia, exist_ok=True)
for rel in ("Data/Map044.rxdata", "Data/Map045.rxdata", "Data/Tilesets.rxdata", "Data/PluginScripts.rxdata", "Graphics/Tilesets/EscaleraMetro.png",
            "Graphics/Pictures/Tunel/oscuro_45.png", "Plugins/Ostinato/047_EscaleraMetro.rb", "Plugins/Ostinato/029_TunelVivo.rb"):
    shutil.copy(os.path.join(JUEGO, rel), os.path.join(copia, os.path.basename(rel)))

n = W * H
hoja = Image.new("RGBA", (256, (n + 7) // 8 * 32), (0, 0, 0, 0))
for i in range(n):
    x, y = i % W, i // W
    hoja.paste(img.convert("RGBA").crop((x * T, y * T, x * T + T, y * T + T)), ((i % 8) * T, (i // 8) * T))
hoja.save(os.path.join(JUEGO, "Graphics", "Tilesets", "EscaleraMetro.png"))

rt = os.path.join(JUEGO, "Data", "Tilesets.rxdata")
tss = marshal.load_file(rt)
t = tss[59]
total = 384 + n
t["passages"] = Table(1, total, 1, 1, [15 if (i >= 384 and paso[(i - 384) // W][(i - 384) % W] == "#") else 0 for i in range(total)])
t["priorities"] = Table(1, total, 1, 1, [0] * total)
t["terrain_tags"] = Table(1, total, 1, 1, [0] * total)
open(rt, "wb").write(marshal.dump(tss))

m = P.load_map(45)
m["width"], m["height"] = W, H
vals = [0] * (W * H * 3)
for i in range(n):
    vals[i] = 384 + i
m["data"] = Table(3, W, H, 3, vals)
for e in m["events"].values():
    if str(getattr(e["name"], "value", e["name"])) == "SalirASonaja":
        e["x"] -= 1                                  # la escalera de salida pasa de 16-19 a 15-18 (el destino en Sonaja no cambia)
P.save_map(45, m)

m44 = P.load_map(44)
for e in m44["events"].values():
    if str(getattr(e["name"], "value", e["name"])) == "BajarAlMetro":
        for p in e["pages"]:
            for c in p["list"]:
                if c["code"] == 201 and c["parameters"][1] == 45:
                    c["parameters"][2] -= 1          # llegan a 15-18 (antes 16-19)
P.save_map(44, m44)


def edita(rel, f):
    ruta = os.path.join(JUEGO, rel)
    txt = open(ruta, "rb").read()
    crlf = b"\r\n" in txt
    s = txt.decode("utf-8").replace("\r\n", "\n")
    s = f(s)
    open(ruta, "wb").write((s.replace("\n", "\r\n") if crlf else s).encode("utf-8"))


edita("Plugins/Ostinato/047_EscaleraMetro.rb", lambda s: s.replace('"Escalera metro Sonaja" => [[3, 9, 6, 12], [16, 1, 19, 5]]',
                                                                   '"Escalera metro Sonaja" => [[3, 9, 6, 12], [15, 1, 18, 4]]'))
lam = ", ".join("[%d, %d, %s]" % (x, y, ":parpadea" if i == 1 else ":calida") for i, (x, y) in enumerate(lamparas))
edita("Plugins/Ostinato/029_TunelVivo.rb", lambda s: s.replace(":lamparas => [[145, 145, :calida], [305, 145, :parpadea], [463, 145, :calida]]",
                                                               ":lamparas => [%s]" % lam))
subprocess.run([sys.executable, os.path.join(AQUI, "ambiente45_nuevo.py"), JUEGO, repr(lamparas)], check=True)
subprocess.run([sys.executable, os.path.join(AQUI, "..", "bolas", "compilar.py")], check=True)
print("escrito; copias en", copia)
