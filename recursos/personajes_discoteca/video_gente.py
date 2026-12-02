"""Vídeo de la discoteca (mapa 20) con su gente, sin abrir el juego: las luces de 039_Discoteca (simuladas por
gimnasio_discoteca/video_plugin.py), los eventos «Gente:» de poblar_mapa20.py con su animación (los fotogramas en el
sitio, empezando cada uno en su fase), el camarero por su ruta y Kaia entrando por la puerta hasta la escalera.

  python3 video_gente.py <carpeta del juego> <salida.mp4> [segundos]
"""
import os
import subprocess
import sys

sys.path.insert(0, "/mnt/c/Users/david.martinez/pkmn-devkit")
from devkit.rxdata import marshal  # noqa: E402
from PIL import Image  # noqa: E402

JUEGO, SALIDA = sys.argv[1], sys.argv[2]
SEG = float(sys.argv[3]) if len(sys.argv) > 3 else 14
AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(AQUI, "copias", "_mapa20_sin_gente.png")
subprocess.run([sys.executable, os.path.join(AQUI, "..", "ciudad_mejoras", "dibuja_mapa.py"), JUEGO, "20", BASE,
                "--sin-eventos"], check=True, capture_output=True)
sys.argv = ["video_plugin", BASE, os.path.join(JUEGO, "Graphics", "Pictures", "Discoteca"), SALIDA, str(SEG), "16"]
sys.path.insert(0, os.path.join(AQUI, "..", "gimnasio_discoteca"))
import video_plugin as vp  # noqa: E402

FILA = {2: 0, 4: 1, 6: 2, 8: 3}
PASO = {1: (0, 1), 2: (-1, 0), 3: (1, 0), 4: (0, -1)}          # códigos de movimiento de RPG Maker
DIR_DE = {1: 2, 2: 4, 3: 6, 4: 8}
T_CUADRO = 0.2                                                   # cada fotograma de la animación en el sitio
T_PASO = 0.27                                                    # una casilla andando (velocidad 3)
hojas = {}


def hoja(nombre):
    if nombre not in hojas:
        hojas[nombre] = Image.open(os.path.join(JUEGO, "Graphics", "Characters", nombre + ".png")).convert("RGBA")
    return hojas[nombre]


def cuadro(nombre, direccion, patron):
    h = hoja(nombre)
    cw, ch = h.width // 4, h.height // 4
    return h.crop((patron * cw, FILA[direccion] * ch, patron * cw + cw, FILA[direccion] * ch + ch))


def texto(v):
    v = getattr(v, "value", v)
    return v.decode("utf-8") if isinstance(v, bytes) else v


mapa = marshal.load_file(os.path.join(JUEGO, "Data", "Map020.rxdata"))
gente = []
for e in mapa["events"].values():
    if not texto(e["name"]).startswith("Gente:"):
        continue
    pg = e["pages"][0]
    g = pg["graphic"]
    ruta = [m["code"] for m in pg["move_route"]["list"] if m["code"] in PASO] if pg["move_type"] == 3 else []
    gente.append(dict(nombre=texto(g["character_name"]), x=e["x"], y=e["y"], dir=g["direction"], fase=g["pattern"],
                      anim=pg["step_anime"], ruta=ruta))


def posicion(p, t):
    """(x, y en casillas, dirección, patrón) en el instante t."""
    if not p["ruta"]:
        pat = (p["fase"] + int(t / T_CUADRO)) % 4 if p["anim"] else p["fase"]
        return p["x"], p["y"], p["dir"], pat
    vuelta = len(p["ruta"]) * T_PASO
    k, resto = divmod((t % vuelta) / T_PASO, 1)
    x, y = p["x"], p["y"]
    for code in p["ruta"][:int(k)]:
        x, y = x + PASO[code][0], y + PASO[code][1]
    code = p["ruta"][int(k)]
    dx, dy = PASO[code]
    return x + dx * resto, y + dy * resto, DIR_DE[code], (int(k) * 2 + (1 if resto >= 0.5 else 0)) % 4


def kaia(t):
    """Entra por la puerta (15, 21) y sube por el pasillo hasta la escalera (15, 10); luego se queda mirando arriba."""
    t0, filas = 1.0, 11
    if t < t0:
        return 15, 21, 8, 0
    n = (t - t0) / T_PASO
    if n >= filas:
        return 15, 10, 8, 0
    return 15, 21 - n, 8, int(n * 2) % 4


def dibujar(L, t):
    todos = [(cuadro(p["nombre"], *posicion(p, t)[2:]), *posicion(p, t)[:2]) for p in gente]
    kx, ky, kd, kp = kaia(t)
    todos.append((cuadro("kaia", kd, kp), kx, ky))
    for img, x, y in sorted(todos, key=lambda a: a[2]):        # los de abajo tapan a los de arriba
        vp.sprite(L, img, round(x * 32 + 16), round(y * 32 + 32), img.width // 2, img.height)


vp.PERSONAJES = dibujar
vp.grabar()
