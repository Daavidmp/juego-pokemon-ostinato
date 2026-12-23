"""Pokelocke Sword: Ryujinx (emulador de Switch) portable en tools/ryujinx, con el juego en el hueco del layout.

- Ryujinx va en modo portable: sus datos (claves, firmware, partidas) en tools/ryujinx/publish/portable. Las claves
  (prod.keys) y el firmware los pone el jugador, sacados de su Switch; Pokelocke no los descarga.
- Va en su propio proceso (comun.vivo['ryujinx']), aparte del de Citra: nada de Y (lectura de memoria, normas, copias
  de la partida) mira este juego. Solo la capa del layout (capa.py) lo tiene en cuenta.
- Encaje: dentro de la ventana de Ryujinx el juego se pinta en una ventana hija (la del renderizador). Se mueve y se
  redimensiona la ventana principal hasta que esa hija cae justo en el hueco del layout; el menú y la barra de estado
  quedan fuera del hueco y los tapa la capa. Que salga esa hija es también la señal de que el juego ya ha cargado.
- Alt+Q, como con Citra: pasa Ryujinx a una ventana normal (2/3 de la pantalla, centrada) y esconde la capa del
  layout; otra vez Alt+Q lo vuelve a encajar en el hueco con el layout encima. Solo con el juego ya cargado.
"""
import ctypes
import hashlib
import json
import os
import shutil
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
ESPADA_ID = '0100ABF008968000'
# PokeFeur (randomizador de Espada/Escudo 1.3.2 pensado para nuzlocke, GPL-3.0), fijado a un commit revisado
POKEFEUR_ZIP = 'https://github.com/JonatanUHC/PokeFeurRandomSWSH/archive/e69afd5b9d4e5f892237bb7fb30aed10101d9c0a.zip'
# lo que PokeFeur deja en el Ryujinx de %AppData%: el mod, su lista activada y la config del módulo en juego (exlaunch)
POKEFEUR_RUTAS = (f'mods/contents/{ESPADA_ID}', f'games/{ESPADA_ID.lower()}/mods.json', 'sdcard/config/swsh-mods-exl')
# las normas de Pokelocke Sword en PokeFeur (sin ventana): fuerza parecida a la del original (sube sola con la historia),
# entrenadores +35 % de nivel y sin legendarios, combates importantes con 6, MT y DT al azar, intercambios al azar sin
# legendarios, evoluciones por intercambio a nivel, level caps de los líderes en el juego y shinies visibles en el mapa
POKEFEUR_NORMAS = ['-GameVersion', 'Sword', '-TrainerSpeciesMode', 'SimilarBST', '-TrainerMoveMode', 'LastLevelUp4',
                   '-TrainerLevelMultiplier', '1.35', '-ForceBossTeamsToSix', '-BossTeamsToSixScope', 'MajorBosses',
                   '-TrainerLegendaryPolicy', 'None', '-GrassEncounterMode', 'SimilarBST', '-StaticEncounterMode', 'SimilarBST',
                   '-GiftMode', 'SimilarBST', '-StarterMode', 'SimilarBST', '-TradeMode', 'Random',
                   '-TmMoveMode', 'Random', '-RandomizeTechnicalRecords', '-NormalizeTradeEvolutions:$true',
                   '-TradeEvolutionLevel', '40', '-GymLeagueStoryLevelCap', '-ModOverworldShiny', '-ReportLanguage', 'en']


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


def hay_mod():
    p = portable()
    return bool(p) and (p / POKEFEUR_RUTAS[0]).exists()


def estado(rom):
    return {'instalado': bool(exe()), 'claves': hay_claves(), 'firmware': hay_firmware(), 'mod': hay_mod(),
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
    poner_red()
    if rom:
        import espada                   # aquí: espada importa este módulo
        espada.preparar_partidas()      # estilo Fijo y caramelo infinito, con el juego aún cerrado
    print(time.strftime('%H:%M:%S'), 'abrir Ryujinx', 'con el juego' if rom else 'sin juego', flush=True)
    comun.vivo.update(ryujinx=subprocess.Popen([str(e)] + ([str(rom)] if rom else []), cwd=str(e.parent)),
                      ryu_lanzado=time.time(), ryu_visto=None, ryu_juego=bool(rom))
    if rom and os.name == 'nt':
        threading.Thread(target=encajar, daemon=True).start()
        yo = [sys.executable] if getattr(sys, 'frozen', False) else [sys.executable, str(Path(__file__).with_name('main.py'))]
        comun.vivo['ryu_capa'] = subprocess.Popen(yo + ['--capa'])   # la misma capa que con Y: pinta /overlay?capa=1 (el de Espada)


def clave_grupo():
    """La contraseña de grupo LDN de Ryujinx («Ryujinx-» y 8 hexadecimales): la misma para todos los Pokelocke del
    mismo anfitrión (sale de su certificado), así en el servidor público de Ryujinx solo os veis entre vosotros."""
    import conexion
    pem = comun.red.get('sesion') and conexion.certificado_servidor()
    return pem and 'Ryujinx-' + hashlib.sha256(pem.encode()).hexdigest()[:8]


def poner_red():
    """Juego en red de Espada (Comunicación local del juego): Ryujinx LDN con la contraseña del grupo. Sin sesión
    online no se toca nada. Si Ryujinx aún no ha creado su Config.json, se pone la próxima vez."""
    f, clave = portable() / 'Config.json', clave_grupo()
    if not clave or not f.exists():
        return
    try:
        cfg = json.loads(f.read_text(encoding='utf-8-sig'))
        modo = 'LdnRyu' if isinstance(cfg.get('multiplayer_mode'), str) else 1      # MultiplayerMode.LdnRyu
        if cfg.get('multiplayer_mode') != modo or cfg.get('multiplayer_ldn_passphrase') != clave:
            cfg.update(multiplayer_mode=modo, multiplayer_ldn_passphrase=clave)
            f.write_text(json.dumps(cfg, indent=2), encoding='utf-8')
    except (OSError, ValueError) as e:
        print('no se pudo poner el juego en red de Ryujinx:', e, flush=True)


def abrir_carpeta_claves():
    c = carpeta_claves()
    if not c:
        raise RuntimeError('Falta Ryujinx: tiene que estar en tools/ryujinx (Ryujinx.exe).')
    c.mkdir(parents=True, exist_ok=True)
    if os.name == 'nt':
        os.startfile(c)


def pasar_mod(origen, destino):
    """Copia el mod de PokeFeur del Ryujinx «origen» al «destino» (sustituye el que hubiera) y corrige las rutas
    de mods.json, que apuntan a la carpeta de origen. Devuelve si había mod."""
    if not (origen / POKEFEUR_RUTAS[0]).exists():
        return False
    for rel in POKEFEUR_RUTAS:
        o, d = origen / rel, destino / rel
        if o.is_dir():
            shutil.rmtree(d, ignore_errors=True)
            shutil.copytree(o, d)
        elif o.exists():
            d.parent.mkdir(parents=True, exist_ok=True)
            lista = json.loads(o.read_text(encoding='utf-8-sig'))
            for m in lista.get('mods', []):
                if str(m.get('path', '')).lower().startswith(str(origen).lower()):
                    m['path'] = str(destino) + m['path'][len(str(origen)):]
            d.write_text(json.dumps(lista, indent=2), encoding='utf-8')
    return True


def quitar_dinamax(mods, romfs):
    """Ningún entrenador dinamaxiza ni gigamaxiza: quita la marca «puede dinamaxizar» (bit 31 del u32 en +0x1C de
    cada Pokémon de 0x20 bytes) en los trainer_poke del mod; los que el mod no trae se copian antes del volcado."""
    cambiados = 0
    for mod in [m for m in mods.iterdir() if (m / 'romfs').is_dir()] if mods.exists() else []:
        dest = mod / 'romfs' / 'bin' / 'trainer' / 'trainer_poke'
        dest.mkdir(parents=True, exist_ok=True)
        for f in (Path(romfs) / 'bin' / 'trainer' / 'trainer_poke').glob('trainer_poke_*.bin'):
            if not (dest / f.name).exists():
                shutil.copy2(f, dest / f.name)
        for f in dest.glob('trainer_poke_*.bin'):
            b = bytearray(f.read_bytes())
            for o in range(0x1C + 3, len(b) - len(b) % 0x20, 0x20):
                if b[o] & 0x80:
                    b[o] &= 0x7F
                    cambiados += 1
            f.write_bytes(bytes(b))
    return cambiados


def _campo_fb(b, tabla, n):
    """Dirección del campo n de una tabla FlatBuffers, o None si la tabla no lo lleva (vale su defecto, 0)."""
    vt = tabla - int.from_bytes(b[tabla:tabla + 4], 'little', signed=True)
    if 4 + 2 * n + 2 > int.from_bytes(b[vt:vt + 2], 'little'):
        return None
    o = int.from_bytes(b[vt + 4 + 2 * n:vt + 6 + 2 * n], 'little')
    return tabla + o if o else None


def trueque_libre(mods):
    """Intercambios con NPC: el NPC no pide ningún Pokémon concreto. En field_trade.bin (EncounterTradeArchive de
    pkNX: campo 8 lo que da, 17 y 18 la forma y la especie que pide) se ponen a 0 la especie y la forma pedidas.
    SIN PROBAR en el juego: si con 0 no acepta nada, se ve al intentar el primer intercambio."""
    cambiados = 0
    for f in mods.glob('*/romfs/bin/script_event_data/field_trade.bin') if mods.exists() else []:
        b = bytearray(f.read_bytes())
        raiz = int.from_bytes(b[0:4], 'little')
        v = _campo_fb(b, raiz, 0)
        v += int.from_bytes(b[v:v + 4], 'little')
        for k in range(int.from_bytes(b[v:v + 4], 'little')):
            p = v + 4 + 4 * k
            t = p + int.from_bytes(b[p:p + 4], 'little')
            for n, tam in ((17, 1), (18, 4)):
                a = _campo_fb(b, t, n)
                if a is not None and any(b[a:a + tam]):
                    b[a:a + tam] = bytes(tam)
                    cambiados += n == 18
        f.write_bytes(bytes(b))
    return cambiados


def hay_python():
    """PokeFeur necesita Python 3 (lo busca como «py -3», «python» o «python3»); el Pokelocke instalado no lo lleva."""
    for orden in (['py', '-3', '--version'], ['python', '--version'], ['python3', '--version']):
        try:
            r = subprocess.run(orden, capture_output=True, text=True, timeout=15,
                               creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
        except (OSError, subprocess.SubprocessError):
            continue
        if (r.stdout + r.stderr).strip().startswith('Python 3'):
            return True
    return False


def pokefeur(romfs, exefs):
    r"""Randomiza Espada con PokeFeur (lo descarga a tools/pokefeur la primera vez) con las normas de Pokelocke Sword,
    sin su ventana, y pasa el mod al Ryujinx de Pokelocke: PokeFeur solo sabe instalarlo en %AppData%\Ryujinx."""
    import emulador
    if not exe():
        raise RuntimeError('Falta Ryujinx: tiene que estar en tools/ryujinx (Ryujinx.exe).')
    if jugando():
        raise RuntimeError('Cierra Ryujinx antes de randomizar.')
    if not hay_python():
        raise RuntimeError('Para randomizar Espada hace falta Python 3. Instálalo desde python.org (marca «Add python.exe '
                           'to PATH»), cierra y abre Pokelocke y vuelve a pulsar «Randomizar…».')
    raiz = comun.TOOLS / 'pokefeur'
    ps1 = next(raiz.rglob('CustomSwShRandomizer.ps1'), None) if raiz.exists() else None
    if not ps1:
        emulador.descargar_zip(POKEFEUR_ZIP, raiz, 'PokeFeur')
        ps1 = next(raiz.rglob('CustomSwShRandomizer.ps1'))
    comun.tarea('Randomizando Espada con PokeFeur (unos minutos)…', paso=2)
    r = subprocess.run(['powershell', '-NoLogo', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', str(ps1), '-NoGui',
                        '-SourceRomfs', str(romfs), '-SourceExefs', str(exefs)] + POKEFEUR_NORMAS,
                       cwd=str(ps1.parent), capture_output=True, text=True, errors='replace',
                       creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
    (comun.TOOLS / 'pokefeur.log').write_text(r.stdout + '\n' + r.stderr, encoding='utf-8')
    if r.returncode:
        raise RuntimeError(f'PokeFeur ha fallado (detalles en tools/pokefeur.log): {(r.stderr or r.stdout).strip()[-300:]}')
    comun.tarea('Pasando el mod a Ryujinx…', paso=3)
    if not pasar_mod(Path(os.environ.get('APPDATA', '')) / 'Ryujinx', portable()):
        raise RuntimeError('PokeFeur no ha dejado ningún mod de Espada (detalles en tools/pokefeur.log).')
    quitar_dinamax(portable() / POKEFEUR_RUTAS[0], romfs)
    trueque_libre(portable() / POKEFEUR_RUTAS[0])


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


def capa_visible(ver):
    """Enseña o esconde la capa del layout (las ventanas del proceso de la capa), como Capa() del lanzador de Citra."""
    p = comun.vivo.get('ryu_capa')
    if not p or p.poll() is not None:
        return
    u = ctypes.windll.user32

    @ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)
    def mira(h, _):
        pid = ctypes.c_ulong()
        u.GetWindowThreadProcessId(ctypes.c_void_p(h), ctypes.byref(pid))
        if pid.value == p.pid and (ver or u.IsWindowVisible(ctypes.c_void_p(h))):
            ex = u.GetWindowLongW(ctypes.c_void_p(h), -20)
            if ex & 0x80 and ex & 0x08000000:            # WS_EX_TOOLWINDOW y WS_EX_NOACTIVATE: la capa, no otra cosa
                u.ShowWindow(ctypes.c_void_p(h), 8 if ver else 0)   # SW_SHOWNA / SW_HIDE
        return True
    u.EnumWindows(mira, None)


def en_ventana(principal):
    """Ryujinx en una ventana normal de 2/3 de la pantalla, centrada (lo mismo que EnVentana del lanzador de Citra)."""
    u = ctypes.windll.user32
    w, h = u.GetSystemMetrics(0), u.GetSystemMetrics(1)
    vw, vh = w * 2 // 3, h * 2 // 3
    if u.IsZoomed(ctypes.c_void_p(principal)):
        u.ShowWindow(ctypes.c_void_p(principal), 9)
    u.SetWindowPos(ctypes.c_void_p(principal), ctypes.c_void_p(-2), (w - vw) // 2, (h - vh) // 2, vw, vh, 0x0040)  # HWND_NOTOPMOST, SWP_SHOWWINDOW
    al_frente(principal)


class MSG(ctypes.Structure):
    _fields_ = [('hwnd', ctypes.c_void_p), ('message', ctypes.c_uint), ('wParam', ctypes.c_size_t), ('lParam', ctypes.c_ssize_t),
                ('time', ctypes.c_ulong), ('x', ctypes.c_long), ('y', ctypes.c_long)]


def _alt_q():
    """True si se ha pulsado Alt+Q (el atajo está registrado en este hilo)."""
    m, pulsado = MSG(), False
    while ctypes.windll.user32.PeekMessageW(ctypes.byref(m), None, 0, 0, 1):
        if m.message == 0x0312:                           # WM_HOTKEY
            pulsado = True
    return pulsado


def encajar():
    """Mientras Ryujinx siga abierto: espera a que salga el juego, lo pone delante y lo mantiene en el hueco.
    Alt+Q cambia entre eso y una ventana normal sin el layout."""
    proceso = comun.vivo['ryujinx']
    u = ctypes.windll.user32
    atajo = u.RegisterHotKey(None, 1, 0x0001 | 0x4000, ord('Q'))   # MOD_ALT | MOD_NOREPEAT
    ventana = False
    while proceso.poll() is None:
        try:
            principal = ventana_principal(proceso.pid)
            juego = principal and ventana_juego(principal)
            for _ in range(10):                           # el atajo se mira cada 0,1 s
                if _alt_q() and juego and comun.vivo.get('ryu_visto'):
                    ventana = not ventana
                    print(time.strftime('%H:%M:%S'), 'Alt+Q: Ryujinx', 'en ventana' if ventana else 'en el layout', flush=True)
                    if ventana:
                        capa_visible(False)
                        en_ventana(principal)
                    else:
                        ajustar(principal, juego)
                        capa_visible(True)
                        al_frente(principal)
                if ventana:
                    capa_visible(False)                   # la capa se vuelve a poner delante sola
                time.sleep(0.1)
            if ventana:
                continue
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
    if atajo:
        u.UnregisterHotKey(None, 1)
