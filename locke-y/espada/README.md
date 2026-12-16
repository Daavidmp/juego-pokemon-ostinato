# Pokelocke Espada (diseño del overlay)

Layout elegido: **Q** (pantalla del juego 1420x799 a la izquierda, equipo en 6 tarjetas debajo, panel derecho con logo, siguiente líder y vidas).

- Diseño en Claude Design (privado): https://claude.ai/artifact/6XARAt1xceqvGuUAVz4u7a, tablero `LayoutQ`.
- `assets/lideres/`: los 8 líderes de Espada (Milo, Nessa, Kabu, Bea, Opal, Gordie, Piers, Raihan), 318x180 con fondo transparente.
- `assets/fondo-espada-1920x1080.jpg`: fondo generado con Firefly (el lobo azul con la tormenta).
- `referencias/maqueta-espada.png` y `prompts-firefly.md`: composición y prompts para generar las piezas de interfaz en Firefly.
- El vial y su tecla E son los de Pokelocke (`locke-y/assets/vial.png`).

Decisiones del diseño:
- Solo se muestra el **siguiente líder**, con su dibujo ocupando la tarjeta y sobresaliendo por arriba, y el **level cap** abajo a la izquierda como contador de dos dígitos. Cambia de líder al avanzar.
- 25 vidas en una cuadrícula de 5x5. Los fan arts del equipo van en las 6 tarjetas.
- Los level caps del diseño (14 a 56) son inventados, hay que poner los reales.
