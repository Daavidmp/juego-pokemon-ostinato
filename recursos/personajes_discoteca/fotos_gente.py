"""Fotos de la discoteca (mapa 20) CON las luces y la oscuridad de 039_Discoteca (simuladas por gimnasio_discoteca/video_plugin.py).

  python3 fotos_gente.py <carpeta del juego (o la previa)> <prefijo de salida> [segundos]

Saca dos fotos: <prefijo>_normal.png y <prefijo>_torneo.png (interruptor 96 en ON: la gente ya acercada al centro, el circulo libre y
los gemelos en el borde). Cada foto es un instante distinto de las luces (los focos giran), a doble tamano.
"""
import os
import subprocess
import sys

sys.path.insert(0, "/mnt/c/Users/david.martinez/pkmn-devkit")
from devkit.rxdata import marshal  # noqa: E402
from PIL import Image  # noqa: E402

JUEGO, PREFIJO = sys.argv[1], sys.argv[2]
T_FOTO = float(sys.argv[3]) if len(sys.argv) > 3 else 2.0
AQUI = os.path.dirname(os.path.abspath(__file__))
REAL = os.path.join(AQUI, "..", "..", "Pokémon Ostinato")
BASE = os.path.join(AQUI, "copias", "_mapa20_sin_gente.png")
subprocess.run([sys.executable, os.path.join(AQUI, "..", "ciudad_mejoras", "dibuja_mapa.py"), JUEGO, "20", BASE, "--sin-eventos"],
               check=True, capture_output=True)
sys.argv = ["video_plugin", BASE, os.path.join(REAL, "Graphics", "Pictures", "Discoteca"), "/tmp/no_se_usa.mp4", "1", "16"]
sys.path.insert(0, os.path.join(AQUI, "..", "gimnasio_discoteca"))
import video_plugin as vp  # noqa: E402

FILA = {2: 0, 4: 1, 6: 2, 8: 3}
PASO = {1: (0, 1), 2: (-1, 0), 3: (1, 0), 4: (0, -1)}
DIR_DE = {1: 2, 2: 4, 3: 6, 4: 8}
T_CUADRO, T_PASO = 0.2, 0.27
hojas = {}


def hoja(n):
    if n not in hojas:
        hojas[n] = Image.open(os.path.join(JUEGO, "Graphics", "Characters", n + ".png")).convert("RGBA")
    return hojas[n]


def cuadro(n, d, pat):
    h = hoja(n)
    cw, ch = h.width // 4, h.height // 4
    return h.crop((pat * cw, FILA[d] * ch, pat * cw + cw, FILA[d] * ch + ch))


def texto(v):
    v = getattr(v, "value", v)
    return v.decode("utf-8") if isinstance(v, bytes) else v


mapa = marshal.load_file(os.path.join(JUEGO, "Data", "Map020.rxdata"))


def pagina_activa(e, torneo):
    act = None
    for p in e["pages"]:
        c = p["condition"]
        ok = True
        for v, i in (("switch1_valid", "switch1_id"), ("switch2_valid", "switch2_id")):
            if c[v]:
                ok = ok and ((torneo and c[i] == 96) or False)       # el 97 siempre en OFF; el 96 segun el estado
        if ok:
            act = p
    return act


def gente(torneo):
    out = []
    for e in mapa["events"].values():
        if not texto(e["name"]).startswith("Gente:"):
            continue
        pg = pagina_activa(e, torneo)
        g = pg["graphic"]
        nom = texto(g["character_name"])
        if not nom:
            continue
        pasos = [m["code"] for m in pg["move_route"]["list"] if m["code"] in PASO] if pg["move_type"] == 3 else []
        x, y, d = e["x"], e["y"], g["direction"]
        rep = pg["move_route"]["repeat"] if pg["move_type"] == 3 else False
        if pasos and not rep:                 # ir al sitio: se queda donde acaba la ruta
            for code in pasos:
                x, y = x + PASO[code][0], y + PASO[code][1]
            d = DIR_DE[pasos[-1]]
            pasos = []
        out.append(dict(nombre=nom, x=x, y=y, dir=d, fase=g["pattern"], anim=pg["step_anime"], ruta=pasos))
    return out


def posicion(p, t):
    if not p["ruta"]:
        return p["x"], p["y"], p["dir"], ((p["fase"] + int(t / T_CUADRO)) % 4 if p["anim"] else p["fase"])
    k, resto = divmod((t % (len(p["ruta"]) * T_PASO)) / T_PASO, 1)
    x, y = p["x"], p["y"]
    for code in p["ruta"][:int(k)]:
        x, y = x + PASO[code][0], y + PASO[code][1]
    dx, dy = PASO[p["ruta"][int(k)]]
    return x + dx * resto, y + dy * resto, DIR_DE[p["ruta"][int(k)]], (int(k) * 2 + (1 if resto >= 0.5 else 0)) % 4


for estado, torneo, t in (("normal", False, T_FOTO), ("torneo", True, T_FOTO + 1.3)):
    G = gente(torneo)

    def dibujar(L, tt, G=G):
        todos = []
        for p in G:
            x, y, d, pat = posicion(p, tt)
            todos.append((cuadro(p["nombre"], d, pat), x, y))
        for img, x, y in sorted(todos, key=lambda a: a[2]):
            vp.sprite(L, img, round(x * 32 + 16), round(y * 32 + 32), img.width // 2, img.height)

    vp.PERSONAJES = dibujar
    fr = vp.fotograma(t)
    Image.fromarray(fr).resize((fr.shape[1] * 2, fr.shape[0] * 2), Image.NEAREST).save("%s_%s.png" % (PREFIJO, estado))
    print(estado, len(G), "personajes ->", "%s_%s.png" % (PREFIJO, estado))
