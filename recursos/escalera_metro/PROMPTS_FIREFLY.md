# Mapa 45 «Escalera metro Sonaja»: regenerarlo con un sitio nuevo a la derecha (escalera al metro) y mejores planos de pared

El mapa sigue igual (en Z: entras por abajo a la izquierda, rellano con pared, sales por la escalera de arriba a la derecha) y crece de 25x14 a 33x14
casillas (1056x448, 32 px por casilla; pide 21:9, es 2,36:1). El rellano sigue 12 casillas al este y acaba en una escalera que BAJA al metro (casillas 28-31,
filas 9-13, hacia abajo de la pantalla, como la de la izquierda). Pared: lámparas, el plano del metro más grande donde estaba y otro nuevo, y el cartel del metro.

## Referencias
- Imagen 1 (manda la distribución): `3_plano_a_escala_33x14.png`
- Imagen 2 (solo estilo y textura de la pared): `4_ref_estilo_pared.png`
- Imagen 3 (el plano del metro de ahora, para mejorarlo): `5_ref_plano_de_pared_actual.png`
- Para pintar solo lo nuevo y dejar lo de la izquierda idéntico: `1_base_para_firefly.png` + `2_mascara.png`

## Prompt
```
Image 1 is the exact layout of a game map and the ONLY source for what goes where: every wall, floor, staircase, railing and object must be in the same place and the same size as in image 1, one square of image 1 is one 32-pixel tile. Image 2 is only a style and texture reference for the wall, lamps and posters. Image 3 is the subway route map that hangs on the wall today: redraw it better. Recreate image 1 as a top-down pixel art game map of an old underground station landing, in the exact style of image 2: a dark gray worn wall along the top of the landing with warm round wall lamps that glow, a light gray stone floor with thin grid lines, a blue-gray metal railing along the edge over a black void, concrete stairs with moss and vines, a cream light at the top of the exit stairs, crisp hard pixel edges, no anti-aliasing. Layout colors: dark gray is the wall, yellow is a warm wall lamp, magenta is a pink neon disco poster with a mirror ball, blue is a framed subway route map, orange is a round orange subway sign, light gray striped is a concrete staircase (the white triangle shows which way it goes: the left one goes up, the exit one at the top goes up, the new one on the far right goes DOWN into darkness), slate is the metal railing, black is void. The three blue rectangles must be framed subway route maps: a light cream panel with a thin dark frame and a clean schematic of colored metro lines (blue, red, yellow, green) with straight and diagonal segments, round station dots, one interchange circle and a small you-are-here dot, NO text, NO letters, NO numbers; the second one is the same kind of map with a different line layout. The new staircase on the far right goes down into darkness: worn steps getting darker toward the bottom, metal railings on both sides, an old subway sign above it. No characters, no people, no text.
```

Negativo (si lo pide): `text, letters, numbers, logo, watermark, people, characters, blurry, 3d, isometric, perspective, anti-aliasing`.

## Colores del plano
gris oscuro = pared · amarillo = lámpara · magenta = cartel de discoteca con bola · azul = plano del metro · naranja = cartel redondo del metro · gris rayado = escalera (triángulo = hacia dónde: la nueva BAJA) · pizarra = barandilla · negro = vacío.

## Después (lo hago yo)
Comparar con lo de ahora (que lo de siempre no se haya movido), trocear a un tile por casilla en el tileset 59, ampliar el mapa 45 a 33 de ancho, paso y prioridades de lo nuevo (la escalera
nueva sin destino hasta que exista el mapa del metro), mover el pie de la boca (eventos de Sonaja) si cambia algo, y la oscuridad/luces si las hubiera.
