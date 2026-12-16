# Tren de metro para el mapa 46 (se anima encima de la vía)

El movimiento a lo ancho del mapa lo hago por código (el tren entra por la boca de túnel de un lado y sale por el otro), así que lo que hace falta de Firefly es el TREN bien dibujado
y unos pocos fotogramas de vibración/luces. Si los 4 fotogramas salen distintos entre sí, elige el mejor y los demás los saco yo por código (desplazarlo 1 px, parpadeo de ventanas y faros).

Formato: 21:9. Fondo verde puro #00FF00 para recortarlo. Cada fila es el MISMO tren, mismo tamaño y misma posición.

## Referencias
- Imagen 1 (manda la composición): `1_guia_composicion_4_fotogramas.png` (4 filas, un tren de 3 vagones que va hacia la derecha; los puntos de la izquierda son solo el número de fotograma)
- Imagen 2 (estilo, paleta y píxel): `2_ref_estilo_anden_y_via.png`
- Imagen 3 (franja naranja y turquesa de la pared, para pintar el tren a juego): `3_ref_franja_naranja_y_turquesa.png`

## Prompt
```
Image 1 is the exact layout of a sprite sheet: four rows, each row is one animation frame of the SAME metro train, a train of three carriages moving to the right, with exactly the same size and the same position in every row, on a solid pure green #00FF00 background, no grid lines, no text, no numbers, no ground, no rails, no shadows outside the train. Image 2 and 3 are only style references: the same top-down pixel art as image 2, crisp hard pixel edges, no anti-aliasing, the same dark worn palette, and the train painted to match the teal and orange stripe of image 3. Draw an old underground metro train seen from above with a slight three-quarter tilt: the roof is visible on top with air vents and small roof lamps, and below it the southern side of the carriages with warm yellow lit windows, sliding doors, a thin teal stripe above a thin orange stripe running along the whole side, rivets and worn dark blue-gray paint with a few rust stains, and a dark undercarriage strip along the bottom edge. The three carriages are connected by short rubber gangways. The front carriage is on the right with a rounded cab, a windshield, two warm headlights and a small roof light. Frame differences between rows must be tiny: row 1 neutral, row 2 the whole train shifted one pixel up and the window lights slightly dimmer, row 3 neutral with brighter headlights, row 4 shifted one pixel down with the window lights slightly dimmer. Do not redesign the train between rows. No people, no passengers, no text, no logos, no numbers.
```

Negativo (si lo pide): `rails, ground, platform, station, people, passengers, text, letters, numbers, logo, watermark, blurry, 3d, isometric, perspective, anti-aliasing, different train in each row`.

## Después (lo hago yo)
Recortar el verde, reducirlo a la escala del juego (el vagón mide unas 13 casillas de largo y ~3 de alto), dejarlo como imagen del plugin y animarlo: entra por la boca de un lado, frena y se
queda unos segundos, vuelve a salir por el otro lado, con vibración suave y las luces; el sonido lo elegimos aparte. La vía (filas 11-13) ya está libre y sin paso.
