# Mapa del metro de Sonaja (se llega por la escalera nueva que baja del mapa 45)

35x15 casillas (32 px; a 48 px por casilla = 1680x720; **21:9 exacto**). Pide la mayor resolución posible (ideal 64 px por casilla = 2240x960: así se reduce exactamente a la mitad).
Este mapa NO tiene ninguna salida: solo la entrada (la escalera por la que bajas del mapa 45, que es también por donde sales). Las bocas de túnel solo son por donde vendrá el tren.
Un andén con la pared arriba (lámparas, dos planos del metro y el cartel de la estación), dos columnas, tres bancos, la línea amarilla del borde y una vía VACÍA
(el tren NO se dibuja: se animará encima) que entra y sale por dos bocas de túnel. La escalera llega arriba a la derecha.

## Referencias
- Imagen 1 (manda la distribución): `3_plano_a_escala_35x15.png`
- Imagen 2 (estilo de pared, lámparas y carteles): `4_ref_estilo_pared_y_lamparas.png`
- Imagen 3 (estilo del suelo, barandillas y escalera): `5_ref_estilo_suelo_y_barandilla.png`
- Imagen 4 (cómo son los planos del metro): `6_ref_plano_del_metro.png`

## Prompt
```
Image 1 is the exact layout of a game map and the ONLY source for what goes where: every wall, floor, column, bench, track, staircase and sign must be in the same place and the same size as in image 1, one square of image 1 is one tile. Images 2, 3 and 4 are only style and texture references: the exact same art style, palette and pixel density must be used (image 2 wall, lamps and posters, image 3 floor tiles, railings and stairs, image 4 the subway route maps). Recreate image 1 as a top-down pixel art game map of an old underground subway station platform, crisp hard pixel edges, no anti-aliasing. Layout colors: dark gray is the worn wall with warm round wall lamps (yellow squares), the blue rectangles are framed subway route maps (cream panel with colored metro lines, no text), the big orange rectangle is a large station name sign: a hanging board with a thick orange frame and a plain light plate inside with a round orange subway roundel at its left, NO letters; the gray tiled area is the stone platform floor with thin grid lines and cracks; brown rectangles on the floor against the wall are worn wooden benches; the two dark taupe vertical blocks are two thick concrete columns seen from above with their shaft and base; the yellow strip is the yellow safety line at the platform edge; below it is an EMPTY railway track bed with dark gravel, brown wooden sleepers and two steel rails running left to right across the whole map and disappearing into two black tunnel mouths at the left and right edges; below the track is the opposite tunnel wall with lamps; the light gray striped area at the top right is a concrete staircase coming down from above with metal railings on both sides and moss, the white triangle shows it goes down (you arrive from the top). The staircase at the top right is the ONLY way in or out of this room: there are NO doors, NO other stairs, NO exit signs and NO other openings anywhere; the two black tunnel mouths are only the dark tunnel where trains come from, completely dark and closed off (a low dark opening in the wall, no light at the end, no platform, nothing to walk through). IMPORTANT: the track must be completely empty: NO train, NO carriage, NO people, NO characters. No text, no letters, no numbers.
```

Negativo (si lo pide): `train, carriage, locomotive, people, characters, text, letters, numbers, logo, watermark, blurry, 3d, isometric, perspective, anti-aliasing`.

## Colores del plano
gris oscuro = pared · amarillo (cuadrado) = lámpara · azul = plano del metro · naranja grande = cartel de la estación · gris = suelo del andén · marrón sobre el suelo = banco · taupe = columna · franja amarilla = línea de seguridad · negro con traviesas y dos carriles = vía vacía · negro a los lados = boca de túnel · gris rayado con triángulo = escalera que baja.

## Después (lo hago yo)
Trocear a un tile por casilla (tileset nuevo), crear el mapa, paso (andén sí; bancos, columnas, vía y pared no), prioridades (la parte alta de las columnas tapa a Kaia), la escalera conectada
con el mapa 45 (que hoy está bloqueada), la oscuridad y las lámparas, y dejar libre el tramo de vía para el tren animado.
