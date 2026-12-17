"""Monta en los mapas la llegada a Sonaja (plugin 051_SonajaLlegada.rb): Lira en la escalera (45) y en la ciudad (44), Bombo y las puertas de El Local (44),
las salidas del interior del gimnasio (20) hacia la ciudad (44) y los interruptores 98-100 nombrados.
  python3 montar.py        (RPG Maker y el juego CERRADOS; copias en copias/<fecha>)
"""
import copy
import os
import shutil
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "bolas"))
from comun import JUEGO, P, marshal, s as txt  # noqa: E402
from devkit.rxdata import rpg  # noqa: E402
from devkit.rxdata.marshal import IvarWrapped  # noqa: E402

w = lambda t: IvarWrapped(t, {"E": True})  # noqa: E731
copia = os.path.join(AQUI, "copias", time.strftime("%Y%m%d_%H%M%S"))
os.makedirs(copia, exist_ok=True)
for n in (19, 20, 44, 45):
    shutil.copy(os.path.join(JUEGO, "Data", "Map%03d.rxdata" % n), copia)
shutil.copy(os.path.join(JUEGO, "Data", "System.rxdata"), copia)

SW_ESCALERA, SW_LLEGADA, SW_ABIERTO = 98, 99, 100


def script(codigo):
    return [rpg.event_command(355, 0, [w(codigo)])]


def quita(m, nombre):
    for k in [k for k, e in m["events"].items() if txt(e["name"]) == nombre]:
        del m["events"][k]


def nuevo_id(m):
    return max(m["events"].keys()) + 1 if m["events"] else 1


def lira_paginas(visible_antes):
    """Lira: visible (o no) hasta acompanar a Kaia (98); desaparece al abrirse El Local (100). Atraviesa todo para no estorbar."""
    g = lambda: rpg.page_graphic("sora", direction=4, pattern=0)  # noqa: E731
    vacio = rpg.page_graphic("")
    p1 = rpg.event_page(graphic=g() if visible_antes else vacio, through=True, move_speed=3)
    p2 = rpg.event_page(graphic=g(), condition=rpg.page_condition(switch1_valid=True, switch1_id=SW_ESCALERA), through=True, move_speed=3)
    p3 = rpg.event_page(graphic=vacio, condition=rpg.page_condition(switch1_valid=True, switch1_id=SW_ABIERTO), through=True)
    return [p1, p2, p3]


# ---- mapa 45: Lira en el rellano + OstSonaja.llegada tras el cartel
m45 = P.load_map(45)
quita(m45, "Lira")
i = nuevo_id(m45)
m45["events"][i] = rpg.event(i, w("Lira"), 12, 6, lira_paginas(True))
for k, e in m45["events"].items():
    if txt(e["name"]) == "SalirASonaja":
        lista = e["pages"][0]["list"]
        if not any(txt(c["parameters"][0]) == "OstSonaja.llegada" for c in lista if c["code"] == 355 and c["parameters"]):
            fin = lista.pop()                                 # el comando vacio final
            lista.extend(script("OstSonaja.llegada"))
            lista.append(fin)
P.save_map(45, m45)

# ---- mapa 44: Lira, Bombo y las tres casillas de la puerta de El Local
m44 = P.load_map(44)
for n in ("Lira", "Bombo", "PuertaElLocal"):
    quita(m44, n)
i = nuevo_id(m44)
m44["events"][i] = rpg.event(i, w("Lira"), 49, 26, lira_paginas(False))
i += 1
m44["events"][i] = rpg.event(i, w("Bombo"), 50, 24, [rpg.event_page(script("OstSonaja.bombo"), graphic=rpg.page_graphic("sonaja_bombo", direction=2, pattern=0), trigger=0)])
m19 = P.load_map(19)
puerta19 = next(e for e in m19["events"].values() if txt(e["name"]) == "Puerta")
for k in range(3):
    i += 1
    cerrada = rpg.event_page(script("OstSonaja.cerrado"), trigger=1)
    lista = copy.deepcopy(puerta19["pages"][0]["list"])
    for c in lista:
        if c["code"] == 201:
            c["parameters"] = [0, 20, 14 + k, 21, 8, 1]
    abierta = rpg.event_page(lista, condition=rpg.page_condition(switch1_valid=True, switch1_id=SW_ABIERTO), trigger=1)
    m44["events"][i] = rpg.event(i, w("PuertaElLocal"), 49 + k, 23, [cerrada, abierta])
P.save_map(44, m44)

# ---- mapa 20: las puertas del interior dan a la plaza de Sonaja, justo debajo de la puerta de El Local
m20 = P.load_map(20)
for e in m20["events"].values():
    if txt(e["name"]) == "Puerta":
        for p in e["pages"]:
            for c in p["list"]:
                if c["code"] == 201:
                    c["parameters"] = [0, 44, 49 + (e["x"] - 14), 25, 2, 1]
P.save_map(20, m20)

# ---- interruptores
FS = os.path.join(JUEGO, "Data", "System.rxdata")
sistema = marshal.load_file(FS)
for k, nom in {98: "Sonaja: Lira acompana a Kaia (combate de la escalera hecho)", 99: "Sonaja: llegada a la ciudad vista", 100: "Sonaja: El Local abierto"}.items():
    sw = sistema["switches"][k]
    if not str(txt(sw)).strip("b'\" "):
        sw.value = nom.encode("utf-8")
marshal.dump_file(FS, sistema)
print("hecho; copias en", copia)
