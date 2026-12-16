# Mapa del metro (forma A), SEGUNDO INTENTO

El primer intento copió la composición del mapa 45 (escalera arriba en el centro, otra abajo a la izquierda y otra oscura abajo a la derecha, y la vía detrás de una barandilla): mis recortes de referencia
llevaban escaleras y barandillas. Ahora las referencias son recortes de ESE intento que no tienen ninguna escalera (pared, suelo, vía, plano) y el prompt prohíbe otras escaleras.
Lo bueno del primer intento se conserva: pared de ladrillo, lámparas, bancos, columnas pegadas a la pared, cartel naranja en blanco, la vía con traviesas.

## Referencias (en `v2_sin_escaleras\`, más el plano de siempre)
- Imagen 1 (manda la distribución): `3_plano_a_escala_35x15.png`
- Imagen 2 (pared de ladrillo, lámparas, bancos, columnas, cartel): `v2_sin_escaleras\2_ref_pared_bancos_columnas_cartel_izq.png` y `2b_ref_pared_cartel_naranja_der.png`
- Imagen 3 (suelo del andén): `v2_sin_escaleras\3_ref_suelo_del_anden.png`
- Imagen 4 (cómo es la vía vacía): `v2_sin_escaleras\4_ref_via_vacia.png`
- Imagen 5 (planos del metro): `v2_sin_escaleras\5_ref_plano_del_metro.png`

## Prompt
```
Image 1 is the exact layout of a game map and the ONLY source for what goes where: every wall, floor, column, bench, track, staircase and sign must be in the same place and the same size as in image 1, one square of image 1 is one tile, and the composition must NOT be copied from any other image. Images 2, 3, 4 and 5 are only close-up texture and style references of single elements (they show no layout): image 2 the dark brick wall with warm lamps, benches, concrete columns and the blank orange station sign, image 3 the stone platform floor tiles, image 4 an empty railway track with sleepers, gravel and steel rails, image 5 a framed subway route map. Recreate image 1 as a top-down pixel art game map of an old underground subway station platform, with exactly the same art style, palette and pixel density as the references, crisp hard pixel edges, no anti-aliasing. Layout colors of image 1: dark gray is the brick wall with warm round wall lamps (yellow squares); the blue rectangles are framed subway route maps (cream panel with colored metro lines, no text); the big orange rectangle is the station name sign, a blank light plate with a thick orange frame and no letters; the gray tiled area is the stone platform floor; brown rectangles against the wall are wooden benches; the two dark taupe blocks are two concrete columns; the yellow strip is the yellow safety line at the platform edge, directly at the edge of the platform with NO railing in front of it; below it is the EMPTY railway track bed with gravel, sleepers and two steel rails running left to right across the whole map and disappearing into two black tunnel mouths at the left and right edges; below the track is the opposite tunnel wall with lamps; the light gray striped area at the top right of image 1 is the ONLY staircase of the whole map, coming down from above, with metal railings on both sides, and nothing else: there is NO other staircase anywhere, no stairs at the top center, none at the bottom left, none at the bottom right, no doors and no other openings; the two black tunnel mouths are completely dark and closed off. The platform is a wide flat stone floor, with no stairs and no railings along it. IMPORTANT: the track must be completely empty: NO train, NO carriage, NO people, NO characters. No text, no letters, no numbers.
```

Negativo: `train, carriage, locomotive, people, characters, text, letters, numbers, logo, watermark, blurry, 3d, isometric, perspective, anti-aliasing, door, exit sign, extra staircase, stairs at the bottom, railing along the track`
