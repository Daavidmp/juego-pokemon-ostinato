"""Dibuja un mapa de RPG Maker XP leyendo los .rxdata (sin abrir el juego).
   python3 dibuja_mapa.py <carpeta del juego> <id del mapa> <salida.png> [--sin-eventos]
Capas 0, 1 y 2 en orden; los autotiles con su casilla central (aproximado); los eventos con el primer fotograma de
su grafico (o su casilla si el grafico es un tile).
"""
import os
import sys

sys.path.insert(0, "/mnt/c/Users/david.martinez/pkmn-devkit")
from devkit.rxdata import marshal  # noqa: E402
from PIL import Image  # noqa: E402

JUEGO, MAPA, SALIDA = sys.argv[1], int(sys.argv[2]), sys.argv[3]
EVENTOS = "--sin-eventos" not in sys.argv
T = 32


def texto(v):
    if isinstance(v, bytes):
        return v.decode("utf-8", "replace")
    return str(getattr(v, "value", v)) if not isinstance(v, str) else v


def abre(carpeta, nombre):
    for ext in (".png", ".PNG", ""):
        p = os.path.join(JUEGO, "Graphics", carpeta, nombre + ext)
        if os.path.isfile(p):
            return Image.open(p).convert("RGBA")
    return None


m = marshal.load_file(os.path.join(JUEGO, "Data", "Map%03d.rxdata" % MAPA))
tilesets = marshal.load_file(os.path.join(JUEGO, "Data", "Tilesets.rxdata"))
ts = tilesets[m["tileset_id"]]
nombre_ts = texto(ts["tileset_name"])
hoja = abre("Tilesets", nombre_ts)
autos = [abre("Autotiles", texto(n)) if texto(n) else None for n in ts["autotile_names"]]
datos = m["data"]
W, H = datos.xsize, datos.ysize
print(f"mapa {MAPA}: {W}x{H}, tileset {m['tileset_id']} ({nombre_ts}, {hoja.size if hoja else 'NO ENCONTRADO'})")

img = Image.new("RGBA", (W * T, H * T), (0, 0, 0, 255))
cache = {}


def casilla(tid):
    if tid in cache:
        return cache[tid]
    t = None
    if tid >= 384 and hoja:
        i = tid - 384
        x, y = (i % 8) * T, (i // 8) * T
        if y + T <= hoja.height:
            t = hoja.crop((x, y, x + T, y + T))
    elif 48 <= tid < 384:
        a = autos[tid // 48 - 1] if tid // 48 - 1 < len(autos) else None
        if a:
            t = a.crop((T, 2 * T, 2 * T, 3 * T)) if a.height >= 3 * T else a.crop((0, 0, T, T))
    cache[tid] = t
    return t


for z in range(3):
    for y in range(H):
        for x in range(W):
            tid = datos[x, y, z]
            if tid:
                t = casilla(tid)
                if t:
                    img.alpha_composite(t, (x * T, y * T))

n_ev = 0
if EVENTOS:
    for ev in (m["events"] or {}).values():
        paginas = ev["pages"]
        if not paginas:
            continue
        g = paginas[0]["graphic"]
        ex, ey = ev["x"], ev["y"]
        if g["tile_id"]:
            t = casilla(g["tile_id"])
            if t:
                img.alpha_composite(t, (ex * T, ey * T))
                n_ev += 1
            continue
        nombre = texto(g["character_name"])
        if not nombre:
            continue
        hojac = abre("Characters", nombre)
        if not hojac:
            continue
        fw, fh = hojac.width // 4, hojac.height // 4
        fila = max(0, g["direction"] // 2 - 1)
        cuadro = hojac.crop((g["pattern"] * fw, fila * fh, g["pattern"] * fw + fw, fila * fh + fh))
        img.alpha_composite(cuadro, (ex * T + T // 2 - fw // 2, ey * T + T - fh))
        n_ev += 1

img.convert("RGB").save(SALIDA)
print("eventos dibujados:", n_ev, "->", SALIDA, img.size)
