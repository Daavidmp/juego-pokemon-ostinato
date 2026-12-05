"""Prueba del torneo de 9 (2.6.0): previa + cuartos + semifinales + final + 3.er puesto, como lo dibujó David.
Muchos torneos con resultados al azar, por el mismo camino que la app (Servidor._editar_torneo).
    python app/test_nueve.py
"""
import random
import tempfile

import online


def torneo(azar):
    s = online.Servidor(tempfile.mkdtemp(), admin='admin')
    js = [f'J{i}' for i in range(9)]
    s.usuarios = {n: {'admin': n == 'admin'} for n in ['admin'] + js}
    s._guardar = lambda: None
    s._usuario = lambda token: 'admin'
    s._editar_torneo('tk', 'crear', {'jugadores': js, 'formato': 'nueve'})
    for _ in range(9):
        s._editar_torneo('tk', 'sacar', {})
    t = s.torneo('tk')['torneo']
    previa = next(p for p in t['partidos'] if p['fase'] == 'previa')
    directos = [n for p in t['partidos'] if p['ronda'] == 0 and p['fase'] == 'principal' for n in p['ab'] if n]
    assert all(previa['ab']) and len(directos) == 7 and set(directos) | set(previa['ab']) == set(js), '2 en la previa, 7 directos'
    jugados = 0
    while True:
        t = s.torneo('tk')['torneo']
        listos = [p for p in t['partidos'] if p['gana'] is None and all(p['ab'])]
        if not listos:
            break
        p = azar.choice(listos)
        s._editar_torneo('tk', 'ganador', {'id': p['id'], 'lado': azar.randint(0, 1)})
        jugados += 1
    t = s.torneo('tk')['torneo']
    parejas = [frozenset(p['ab']) for p in t['partidos']]
    assert jugados == 9 and len(set(parejas)) == 9, '9 enfrentamientos y ninguno repetido'
    c4 = next(p for p in t['partidos'] if p['id'] == 'c4')
    assert next(p for p in t['partidos'] if p['fase'] == 'previa')['ab'][next(p for p in t['partidos'] if p['fase'] == 'previa')['gana']] in c4['ab'], 'quien gana la previa juega el cuarto 4'
    podio = online.Servidor._podio(t)
    assert sorted(podio.values()) == [1, 2, 3], 'campeón, 2.º y 3.º'


def main():
    azar = random.Random(9)
    for _ in range(300):
        torneo(azar)
    print('300 torneos de 9 (previa + cuartos) hasta el podio, sin repetir ningún enfrentamiento: bien')


if __name__ == '__main__':
    main()
