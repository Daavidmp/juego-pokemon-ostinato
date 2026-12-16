"""Pone en el mapa 46 el sitio donde el jugador LLAMA al tren: la maquina de billetes del anden (casillas 16-17, fila 6).
Al pulsar la tecla de accion mirandola sale la pregunta en la banda de dialogos con Si / No; con Si se llama al tren (OstTren.llamar, plugin 050) y sale
«Esperas al metro...»; si ya viene o esta en el anden, «El metro ya viene.».

  python3 anadir_llamada.py   (RPG Maker y el juego CERRADOS; hace copia en copias/)
"""
import copy
import os
import shutil
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "bolas"))
from comun import JUEGO, P  # noqa: E402
from devkit.rxdata import rpg  # noqa: E402
from devkit.rxdata.marshal import IvarWrapped  # noqa: E402

w = lambda t: IvarWrapped(t, {"E": True})  # noqa: E731
copia = os.path.join(AQUI, "copias", time.strftime("%Y%m%d_%H%M%S"))
os.makedirs(copia, exist_ok=True)
shutil.copy(os.path.join(JUEGO, "Data", "Map046.rxdata"), copia)

CODIGO = ["OstTren.pregunta_y_llamada"]            # pregunta y mensajes en la banda de los dialogos (046)


def evento(eid, x, y):
    cmds = [rpg.event_command(355, 0, [w(CODIGO[0])])] + [rpg.event_command(655, 0, [w(l)]) for l in CODIGO[1:]]
    return rpg.event(eid, w("LlamarMetro"), x, y, [rpg.event_page(cmds, trigger=0)])      # trigger 0: tecla de accion


m = P.load_map(46)
for k in [k for k, e in m["events"].items() if str(getattr(e["name"], "value", e["name"])) == "LlamarMetro"]:
    del m["events"][k]
nuevo = max(m["events"].keys()) + 1
m["events"][nuevo] = evento(nuevo, 16, 6)
m["events"][nuevo + 1] = evento(nuevo + 1, 17, 6)
P.save_map(46, m)
print("eventos del mapa 46:", sorted(m["events"].keys()))
