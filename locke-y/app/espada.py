"""Pokelocke Sword: el juego base que se elige al entrar (Mega Pokelocke Y o Pokelocke Sword) y el locke de Espada.

De momento Espada no lee la memoria de ningún emulador: las vidas, el equipo y el siguiente combate se llevan a mano
desde la app y salen en el layout (web/overlay-espada.html). Todo va en la biblioteca, en 'espada', y el juego
elegido en ajustes.base ('y' o 'espada').
"""
import comun
import ryujinx

BASES = ('y', 'espada')
VIDAS = 25
# los combates importantes de Espada, en orden; level cap = el Pokémon más alto del líder (WikiDex) con el +20 % de las
# normas (ryujinx.POKEFEUR_NORMAS), redondeado como PokeFeur
COMBATES = (
    ('Milo', 'Gimnasio · tipo Planta', 24),
    ('Nessa', 'Gimnasio · tipo Agua', 29),
    ('Kabu', 'Gimnasio · tipo Fuego', 32),
    ('Bea', 'Gimnasio · tipo Lucha', 43),
    ('Opal', 'Gimnasio · tipo Hada', 46),
    ('Gordie', 'Gimnasio · tipo Roca', 50),
    ('Piers', 'Gimnasio · tipo Siniestro', 55),
    ('Raihan', 'Gimnasio · tipo Dragón', 58),
    ('Leon', 'Campeón de Galar', 78),
)


def base():
    b = comun.biblio.get('ajustes', {}).get('base')
    return b if b in BASES else 'y'


def poner_base(b):
    if b not in BASES:
        raise ValueError('Juego no válido')
    comun.biblio.setdefault('ajustes', {})['base'] = b


def _datos():
    s = comun.biblio.setdefault('espada', {})
    s.setdefault('vidas', VIDAS)
    s.setdefault('combate', 0)
    s.setdefault('equipo', [None] * 6)
    return s


def estado():
    """Lo que pinta el layout y el panel de Espada (llamar con comun.lock cogido)."""
    s = _datos()
    i = min(max(int(s['combate']), 0), len(COMBATES) - 1)
    nombre, detalle, cap = COMBATES[i]
    return {'vidas': s['vidas'], 'vidas_iniciales': VIDAS, 'ryujinx': ryujinx.estado(s.get('rom')),
            'combate': {'indice': i, 'nombre': nombre, 'detalle': detalle, 'cap': cap},
            'combates': [{'nombre': n, 'detalle': d, 'cap': c} for n, d, c in COMBATES],
            'equipo': list(s['equipo'])}


def _miembro(p):
    if not p:
        return None
    especie = int(p.get('especie') or 0)
    if not 1 <= especie <= 999:
        raise ValueError('Número de Pokédex no válido')
    nombre = str(p.get('nombre') or '').strip()[:20]
    nivel = p.get('nivel')
    nivel = None if nivel in (None, '') else min(max(int(nivel), 1), 100)
    return {'especie': especie, 'nombre': nombre or f'N.º {especie}', 'nivel': nivel, 'muerto': bool(p.get('muerto'))}


def cambiar(d):
    """Cambia lo que venga en d: vidas, combate (índice) y equipo (6 huecos). Llamar con comun.lock cogido."""
    s = _datos()
    if 'vidas' in d:
        s['vidas'] = min(max(int(d['vidas']), 0), VIDAS)
    if 'combate' in d:
        s['combate'] = min(max(int(d['combate']), 0), len(COMBATES) - 1)
    if 'equipo' in d:
        eq = list(d['equipo'] or [])[:6]
        s['equipo'] = [_miembro(p) for p in eq] + [None] * (6 - len(eq))
    return estado()
