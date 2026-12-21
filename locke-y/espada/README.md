# Pokelocke Espada (diseño del overlay)

Layout elegido: **Q** (pantalla del juego 1420x799 a la izquierda, equipo en 6 tarjetas debajo, panel derecho con logo, siguiente líder y vidas).

- Diseño en Claude Design (privado): https://claude.ai/artifact/6XARAt1xceqvGuUAVz4u7a, tablero `LayoutQ`.
- `assets/lideres/`: los 8 líderes de Espada (Milo, Nessa, Kabu, Bea, Opal, Gordie, Piers, Raihan), 318x180 con fondo transparente.
- `assets/fondo-espada-1920x1080.jpg`: fondo generado con Firefly (el lobo azul con la tormenta).
- `referencias/maqueta-espada.png` y `prompts-firefly.md`: composición y prompts para generar las piezas de interfaz en Firefly.
- El vial y su tecla E son los de Pokelocke (`locke-y/assets/vial.png`).
- `assets/logo/`: logo «Pokelocke Sword · El más fuerte» de Firefly (`logo-firefly-original.png`), sin fondo (`logo-espada.png`) y recortado bajo el rótulo para el layout (`logo-espada-layout.png`, 440x222 arriba a la derecha; el bloque del líder y el de vidas bajan 50 px).

Decisiones del diseño:
- Solo se muestra el **siguiente líder**, con su dibujo ocupando la tarjeta y sobresaliendo por arriba, y el **level cap** abajo a la izquierda como contador de dos dígitos. Cambia de líder al avanzar.
- 25 vidas en una cuadrícula de 5x5. Los fan arts del equipo van en las 6 tarjetas. El equipo se lee solo de la partida guardada de Ryujinx (`portable/bis/user/save/*/*/main`, formato de PKHeX) cada vez que el juego guarda; un Pokémon debilitado sale tachado.
- Los level caps del diseño (14 a 56) son inventados, hay que poner los reales.

Cambio del 2026-12-20: fuera la tarjeta del líder con su dibujo. El panel derecho queda así: logo entero (`assets/logo/logo-espada-entero.png`, 460x258), contenedor «Siguiente combate importante» con nombre, detalle y level cap (440x150; se elige en el ajuste `combate`: los 8 líderes y Leon) y panel de vidas más alto (440x618, corazones de 78 px).

## Combates contra el rival (en red)
Con la sesión online iniciada, al pulsar Jugar Pokelocke pone Ryujinx en modo «Ryujinx LDN» con una contraseña de grupo
que sale del certificado del anfitrión: todos los Pokelocke del mismo anfitrión tienen la misma y en el servidor
público de Ryujinx (ldn.ryujinx.app) solo se ven entre ellos. En el juego: botón Y (Comunicación Y) >
Combate, en comunicación local (no por internet). Los dos tenéis que tener la misma versión del juego (1.3.2).
