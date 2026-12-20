"""Pokelocke Sword: Ryujinx (emulador de Switch) portable en tools/ryujinx, con el juego en el hueco del layout.

- Ryujinx va en modo portable: sus datos (claves, firmware, partidas) en tools/ryujinx/publish/portable. Las claves
  (prod.keys) y el firmware los pone el jugador, sacados de su Switch; Pokelocke no los descarga.
- Va en su propio proceso (comun.vivo['ryujinx']), aparte del de Citra: nada de Y (lectura de memoria, normas, copias
  de la partida) mira este juego. Solo la capa del layout (capa.py) lo tiene en cuenta.
- Encaje: dentro de la ventana de Ryujinx el juego se pinta en una ventana hija (la del renderizador). Se mueve y se
  redimensiona la ventana principal hasta que esa hija cae justo en el hueco del layout; el menú y la barra de estado
  quedan fuera del hueco y los tapa la capa. Que salga esa hija es también la señal de que el juego ya ha cargado.
"""
import ctypes
import os
import subprocess
import sys
import threading
import time
import traceback
from pathlib import Path

import comun

HUECO = (23, 23, 1414, 793)          # la pantalla del juego en el layout de Espada (1920x1080), dentro del marco blanco
CAPA_MAX = 180                        # si el juego no sale en este tiempo, la capa deja el cartel y pone el layout
EXTENSIONES = '*.nsp *.xci *.nca *.nro *.nso'


def exe():
    raiz = comun.TOOLS / 'ryujinx'
    f = raiz / 'publish' / 'Ryujinx.exe'
    if f.exists():
        return f
    return next(raiz.rglob('Ryujinx.exe'), None) if raiz.exists() else None


def portable():
    """La carpeta de datos de Ryujinx: con una carpeta «portable» junto al .exe, Ryujinx guarda todo ahí."""
    e = exe()
    return e.parent / 'portable' if e else None


def carpeta_claves():
    p = portable()
    return p / 'system' if p else None


def hay_claves():
    c = carpeta_claves()
    return bool(c) and (c / 'prod.keys').exists()


def hay_firmware():
    p = portable()
    d = p / 'bis' / 'system' / 'Contents' / 'registered' if p else None
    try:
        return bool(d) and d.exists() and any(d.iterdir())
    except OSError:
        return False


def jugando():
    p = comun.vivo.get('ryujinx')
    return p is not None and p.poll() is None


def cargando():
    """Segundos que lleva abriéndose el juego, o None si ya se ve (o no hay juego, o se abrió sin juego)."""
    if not jugando() or not comun.vivo.get('ryu_juego') or comun.vivo.get('ryu_visto'):
        return None
    s = time.time() - comun.vivo.get('ryu_lanzado', 0)
    return None if s > CAPA_MAX else round(s)


def estado(rom):
    return {'instalado': bool(exe()), 'claves': hay_claves(), 'firmware': hay_firmware(),
            'rom': rom, 'rom_existe': bool(rom) and Path(rom).exists(),
            'jugando': jugando(), 'cargando': cargando()}


def lanzar(rom=None):
    """Abre Ryujinx: con el juego (y la capa del layout encima) o solo (para poner el firmware o mirar sus ajustes)."""
    e = exe()
    if not e:
        raise RuntimeError('Falta Ryujinx: tiene que estar en tools/ryujinx (Ryujinx.exe).')
    if jugando():
        h = ventana_principal(comun.vivo['ryujinx'].pid)
        if h:
            al_frente(h)
        return
    if rom:
        if not Path(rom).exists():
            raise RuntimeError(f'No encuentro el juego: {rom}')
        if not hay_claves():
            raise RuntimeError('Faltan las claves de tu Switch (prod.keys). Pulsa «Carpeta de claves» y ponlas ahí.')
    portable().mkdir(parents=True, exist_ok=True)
    print(time.strftime('%H:%M:%S'), 'abrir Ryujinx', 'con el juego' if rom else 'sin juego', flush=True)
    comun.vivo.update(ryujinx=subprocess.Popen([str(e)] + ([str(rom)] if rom else []), cwd=str(e.parent)),
                      ryu_lanzado=time.time(), ryu_visto=None, ryu_juego=bool(rom))
    if rom and os.name == 'nt':
        threading.Thread(target=encajar, daemon=True).start()
        yo = [sys.executable] if getattr(sys, 'frozen', False) else [sys.executable, str(Path(__file__).with_name('main.py'))]
        subprocess.Popen(yo + ['--capa'])                 # la misma capa que con Y: pinta /overlay?capa=1 (el de Espada)


def abrir_carpeta_claves():
    c = carpeta_claves()
    if not c:
        raise RuntimeError('Falta Ryujinx: tiene que estar en tools/ryujinx (Ryujinx.exe).')
    c.mkdir(parents=True, exist_ok=True)
    if os.name == 'nt':
        os.startfile(c)


# ---------- la ventana de Ryujinx en el hueco del layout ----------

class RECT(ctypes.Structure):
    _fields_ = [('l', ctypes.c_long), ('t', ctypes.c_long), ('r', ctypes.c_long), ('b', ctypes.c_long)]


def _rect(h):
    r = RECT()
    ctypes.windll.user32.GetWindowRect(ctypes.c_void_p(h), ctypes.byref(r))
    return r.l, r.t, r.r - r.l, r.b - r.t


def ventana_principal(pid):
    """La ventana visible y con título más grande del proceso."""
    u, halladas = ctypes.windll.user32, []

    @ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)
    def mira(h, _):
        p = ctypes.c_ulong()
        u.GetWindowThreadProcessId(ctypes.c_void_p(h), ctypes.byref(p))
        if p.value == pid and u.IsWindowVisible(ctypes.c_void_p(h)) and u.GetWindowTextLengthW(ctypes.c_void_p(h)) > 0:
            x, y, w, hh = _rect(h)
            halladas.append((w * hh, h))
        return True
    u.EnumWindows(mira, None)
    return max(halladas)[1] if halladas else None


def ventana_juego(principal):
    """La ventana hija donde se pinta el juego: la visible más grande, si ocupa buena parte de la ventana."""
    u, hijas = ctypes.windll.user32, []

    @ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)
    def mira(h, _):
        if u.IsWindowVisible(ctypes.c_void_p(h)):
            x, y, w, hh = _rect(h)
            hijas.append((w * hh, h))
        return True
    u.EnumChildWindows(ctypes.c_void_p(principal), mira, None)
    if not hijas:
        return None
    area, h = max(hijas)
    _, _, w, hh = _rect(principal)
    return h if area > 0.4 * w * hh else None


def hueco_en_pantalla():
    s, ox, oy = comun.encaje()
    x, y, w, h = HUECO
    return ox + round(x * s), oy + round(y * s), round(w * s), round(h * s)


def ajustar(principal, juego):
    """Mueve y redimensiona la ventana para que la del juego quede justo en el hueco. True si ya estaba."""
    u = ctypes.windll.user32
    tx, ty, tw, th = hueco_en_pantalla()
    wx, wy, ww, wh = _rect(principal)
    cx, cy, cw, ch = _rect(juego)
    if max(abs(cx - tx), abs(cy - ty), abs(cw - tw), abs(ch - th)) <= 1:
        return True
    if u.IsZoomed(ctypes.c_void_p(principal)):
        u.ShowWindow(ctypes.c_void_p(principal), 9)       # SW_RESTORE: maximizada no deja moverla
    SWP_NOZORDER, SWP_NOACTIVATE = 0x0004, 0x0010
    u.SetWindowPos(ctypes.c_void_p(principal), None, wx + (tx - cx), wy + (ty - cy), ww + (tw - cw), wh + (th - ch),
                   SWP_NOZORDER | SWP_NOACTIVATE)
    return False


def al_frente(h):
    u = ctypes.windll.user32
    yo, suyo = ctypes.windll.kernel32.GetCurrentThreadId(), u.GetWindowThreadProcessId(ctypes.c_void_p(u.GetForegroundWindow()), None)
    unido = suyo and suyo != yo and u.AttachThreadInput(yo, suyo, True)
    u.BringWindowToTop(ctypes.c_void_p(h))
    u.SetForegroundWindow(ctypes.c_void_p(h))
    if unido:
        u.AttachThreadInput(yo, suyo, False)


def encajar():
    """Mientras Ryujinx siga abierto: espera a que salga el juego, lo pone delante y lo mantiene en el hueco."""
    proceso = comun.vivo['ryujinx']
    while proceso.poll() is None:
        try:
            principal = ventana_principal(proceso.pid)
            juego = principal and ventana_juego(principal)
            if juego:
                if not comun.vivo.get('ryu_visto'):
                    comun.vivo['ryu_visto'] = time.time()
                    print(time.strftime('%H:%M:%S'), f'juego de Ryujinx a los {time.time() - comun.vivo["ryu_lanzado"]:.0f} s', flush=True)
                    for _ in range(6):                      # dos o tres pasos: la ventana hija se recoloca al cambiar el tamaño
                        if ajustar(principal, juego):
                            break
                        time.sleep(0.3)
                    al_frente(principal)
                else:
                    ajustar(principal, juego)
        except Exception:
            traceback.print_exc()
        time.sleep(1)
