"""Monta el MAPA 46 «Metro Sonaja» (40x14, tileset 60) desde la imagen de Firefly ya cortada tras la via (1584x555) y lo une con la escalera nueva del mapa 45.

  python3 montar_metro.py <imagen 1584x555> [--escribir]

Sin --escribir solo prepara (metro_1280x448.png, paso_metro.txt). Con --escribir escribe el juego (copias en copias/<fecha>): MetroSonaja.png, Tilesets (tileset 60 y la escalera
del 45 deja de estar bloqueada), Map046, Map045 (4 eventos BajarAlMetro), MapInfos, map_metadata.dat y PBS/map_metadata.txt (SnapEdges), 047_EscaleraMetro.rb y compila.
RPG Maker y el juego, CERRADOS. Este mapa NO tiene mas salida que la escalera de entrada (vuelve al 45); la via (filas 11-13) es para el tren animado: sin paso.
"""
import copy
import os
import shutil
import subprocess
import sys
import time

from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "bolas"))
from comun import JUEGO, P, marshal  # noqa: E402
from devkit.rxdata.marshal import IvarWrapped, Table  # noqa: E402

ORIGEN = sys.argv[1]
ESCRIBIR = "--escribir" in sys.argv
MAPA, TS, W, H, T = 46, 60, 40, 14, 32
NOMBRE = "Metro Sonaja"
w = lambda t: IvarWrapped(t, {"E": True})  # noqa: E731

# ---- 1. imagen: 1584x555 -> 1280x448 (40x14 casillas), escala uniforme 0,808, LANCZOS directo
src = Image.open(ORIGEN).convert("RGB")
assert src.size == (1584, 555), src.size
img = src.resize((W * T, H * T), Image.LANCZOS)
img.save(os.path.join(AQUI, "metro_1280x448.png"))

# ---- 2. paso (medido sobre la imagen; casillas de 32 px del juego)
g = [["#"] * W for _ in range(H)]


def pisa(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            g[y][x] = "."


def tapa(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            g[y][x] = "#"


pisa(4, 6, 35, 9)            # el anden (filas 6-9); la linea amarilla (fila 10) y la via (11-13) no se pisan
pisa(19, 2, 22, 5)           # la escalera de entrada (arriba al centro), baja al anden
tapa(10, 6, 11, 8)           # columna izquierda (base y fuste)
tapa(29, 6, 30, 8)           # columna derecha
tapa(7, 6, 9, 6)             # banco 1
tapa(13, 6, 14, 6)           # banco 2
tapa(26, 6, 28, 6)           # banco 3
tapa(16, 6, 17, 6)           # maquina de billetes
tapa(24, 6, 25, 6)           # maquina de bebidas
tapa(31, 6, 31, 6)           # papelera
paso = ["".join(r) for r in g]
open(os.path.join(AQUI, "paso_metro.txt"), "w").write("\n".join(paso) + "\n")
print("paso del metro:\n" + "\n".join(paso))
if not ESCRIBIR:
    sys.exit(0)

# ---- 3. copias
copia = os.path.join(AQUI, "copias", time.strftime("%Y%m%d_%H%M%S"))
os.makedirs(copia, exist_ok=True)
for rel in ("Data/Map045.rxdata", "Data/MapInfos.rxdata", "Data/Tilesets.rxdata", "Data/map_metadata.dat", "Data/PluginScripts.rxdata",
            "PBS/map_metadata.txt", "Plugins/Ostinato/047_EscaleraMetro.rb"):
    shutil.copy(os.path.join(JUEGO, rel), os.path.join(copia, os.path.basename(rel)))

# ---- 4. tileset 60 y la hoja
n = W * H
hoja = Image.new("RGBA", (256, (n + 7) // 8 * T), (0, 0, 0, 0))
for i in range(n):
    x, y = i % W, i // W
    hoja.paste(img.convert("RGBA").crop((x * T, y * T, x * T + T, y * T + T)), ((i % 8) * T, (i // 8) * T))
hoja.save(os.path.join(JUEGO, "Graphics", "Tilesets", "MetroSonaja.png"))
rt = os.path.join(JUEGO, "Data", "Tilesets.rxdata")
tss = marshal.load_file(rt)
t = copy.deepcopy(tss[59])
t["id"] = TS
t["name"] = w("Metro Sonaja")
t["tileset_name"] = w("MetroSonaja")
total = 384 + n
t["passages"] = Table(1, total, 1, 1, [15 if (i >= 384 and paso[(i - 384) // W][(i - 384) % W] == "#") else 0 for i in range(total)])
t["priorities"] = Table(1, total, 1, 1, [0] * total)
t["terrain_tags"] = Table(1, total, 1, 1, [0] * total)
while len(tss) <= TS:
    tss.append(None)
tss[TS] = t
# la escalera nueva del 45 (x 28-31, filas 9-13) deja de estar bloqueada
W45 = 33
t59 = tss[59]
for y in range(9, 14):
    for x in range(28, 32):
        t59["passages"].values[384 + y * W45 + x] = 0
open(rt, "wb").write(marshal.dump(tss))

# ---- 5. mapa 46 y los traslados
m45 = P.load_map(45)
molde = [e for e in m45["events"].values() if str(getattr(e["name"], "value", e["name"])) == "VolverTunel"][0]


def salto(eid, nombre, x, y, a_mapa, dx, dy, d):
    e = copy.deepcopy(molde)
    e["id"], e["name"], e["x"], e["y"] = eid, w(nombre), x, y
    for c in e["pages"][0]["list"]:
        if c["code"] == 201:
            c["parameters"] = [0, a_mapa, dx, dy, d, 1]
    return e


m = copy.deepcopy(m45)
m["width"], m["height"], m["tileset_id"] = W, H, TS
vals = [0] * (W * H * 3)
for i in range(n):
    vals[i] = 384 + i
m["data"] = Table(3, W, H, 3, vals)
m["events"] = {k + 1: salto(k + 1, "SubirALaEscalera", 19 + k, 2, 45, 28 + k, 12, 8) for k in range(4)}
P.save_map(MAPA, m)
sig = max(m45["events"].keys()) + 1
for k in range(4):
    m45["events"][sig + k] = salto(sig + k, "BajarAlMetro", 28 + k, 13, MAPA, 19 + k, 3, 2)
P.save_map(45, m45)

# ---- 6. MapInfos, metadatos
rm = os.path.join(JUEGO, "Data", "MapInfos.rxdata")
inf = marshal.load_file(rm)
i = copy.deepcopy(inf[45])
i["name"], i["parent_id"], i["order"], i["expanded"] = w(NOMBRE), 44, max(v["order"] for v in inf.values()) + 1, False
inf[MAPA] = i
open(rm, "wb").write(marshal.dump(inf))
rd = os.path.join(JUEGO, "Data", "map_metadata.dat")
md = marshal.load_file(rd)
x = copy.deepcopy(md[45])
x.ivars["@id"] = MAPA
x.ivars["@real_name"].value = NOMBRE.encode("utf-8")
md[MAPA] = x
open(rd, "wb").write(marshal.dump(md))
rp = os.path.join(JUEGO, "PBS", "map_metadata.txt")
raw = open(rp, "rb").read()
crlf = b"\r\n" in raw
txt = raw.decode("utf-8").replace("\r\n", "\n").rstrip("\n")
txt += "\n#-------------------------------\n[%03d]\nName = %s\nSnapEdges = true\n" % (MAPA, NOMBRE)
open(rp, "wb").write((txt.replace("\n", "\r\n") if crlf else txt).encode("utf-8"))

# ---- 7. el efecto de subir escalones, y compilar
ruta = os.path.join(JUEGO, "Plugins", "Ostinato", "047_EscaleraMetro.rb")
rawp = open(ruta, "rb").read()
crlfp = b"\r\n" in rawp
s = rawp.decode("utf-8").replace("\r\n", "\n")
a = '"Escalera metro Sonaja" => [[3, 9, 6, 12], [15, 1, 18, 4]]'
assert a in s
s = s.replace(a, '"Escalera metro Sonaja" => [[3, 9, 6, 12], [15, 1, 18, 4], [28, 10, 31, 12]],\n    "Metro Sonaja" => [[19, 2, 22, 5]]')
open(ruta, "wb").write((s.replace("\n", "\r\n") if crlfp else s).encode("utf-8"))
subprocess.run([sys.executable, os.path.join(AQUI, "..", "bolas", "compilar.py")], check=True)
print("escrito; copias en", copia)
