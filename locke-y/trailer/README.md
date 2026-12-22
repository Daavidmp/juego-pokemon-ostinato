# Tráiler del Pokelocke Sword: «La puerta grande»

Tráiler épico del locke: un caballero que perdió contra su rival vuelve a por la revancha. Si gana sale por la puerta
grande; si pierde, a la enfermería. El guion completo, con narrador, música y efectos, está en `GUION.md`.

## Estado (2026-12-22)
- **Estilo: teatrillo de marionetas.** Son caballeros y personajes de madera y hojalata, sin hilos ni varillas, sobre
  decorados de papel recortado. No se ve escenario.
  - Firefly diseña cada marioneta **una sola vez**, entera, de perfil y sobre verde puro.
  - Los scripts la recortan y la animan **entera**: saltitos, inclinarse, cambiar de sitio, caer. **Nunca se trocea ni
    se deforma.** Por eso sale igual en todos los planos.
  - Si hace falta otra postura (el herrero golpeando), se pide a Firefly con la primera como referencia y se alternan,
    como en stop-motion.
- **Descartado:**
  - El manga en blanco y negro y el pixel art (hojas de Firefly y sprites de PixelLab): los caballeros cambiaban de un
    plano a otro.
  - Los caballeros dibujados por código: «están raros».
  - Girar las figuras aplastándolas en horizontal: canta que son planas.
  - Los corazones de las 25 vidas, la cartela «25 VIDAS», los 25 martillazos (ahora son 7) y el título final
    «LA PUERTA GRANDE».
- **Hecho:** los siete actos, encadenados en `imagenes/trailer_completo.mp4` (1:16, sin sonido):
  1. **Prólogo**: tres enemigos que también atacan. El bandido y el soldado caen de un tajo; el bruto, de tres.
  2. **Duelo**: contra el rival, con seis ataques distintos; el héroe pierde.
  3. **Taberna**: los parroquianos le niegan y se apartan.
  4. **Forja**: siete martillazos a una espada al rojo que acaba de acero.
  5. **Camino**: los 8 estandartes de los gimnasios, plantados en primer plano, con el level cap bordado.
  6. **Torre**: tormenta; el rival asoma entre las almenas.
  7. **Puertas**: la puerta grande y la enfermería; entra en la luz.
- **Pendiente:**
  - La música (prompt de Suno en `GUION.md`); con ella se reajustan los cortes al ritmo.
  - La voz del narrador y los efectos de sonido.

## Archivos
- `GUION.md`: el guion de director (narración, planos, música y efectos).
- `SKILLS_USADAS.txt`: las skills y herramientas que se han usado o probado para el tráiler.
- `imagenes/`:
  - `ff_marioneta_*.png`: las marionetas de Firefly, sobre verde: héroe, rival, aldeana, granjero, tabernero, herrero,
    herrero_golpe, bandido, soldado y bruto.
  - `ff_estandarte_*.png`, `ff_yunque.png` y `ff_espada_forja.png`: los objetos.
  - `fondo_*_marionetas.png`: los decorados de Firefly, escalados a 1920x1080: duelo, taberna, forja, camino, torre y
    puertas.
  - `prueba_*.mp4`: cada acto por separado.
  - `trailer_completo.mp4`: el montaje entero.
  - Lo de antes (pixel art, manga, PixelLab) sigue en `pixel/`, `referencias/` y `prueba_pixel*.mp4`.
- `scripts/` (Python con Pillow y numpy; el vídeo sale por el ffmpeg de `imageio-ffmpeg` con libx264, a 1920x1080 y
  24 fps). Todos se lanzan con `python3 <script> imagenes <salida.mp4> [--still t]`; `--still` saca un solo fotograma
  en PNG.
  - `marionetas_comun.py`: lo común.
    - Recorta el verde, con despill. `distancia=True` es para figuras con verde propio.
    - Anima por claves y saltitos.
    - Coloca cada figura con su sombra.
    - Saca el vídeo.
  - Un script por acto: `marionetas_prologo.py`, `marionetas_duelo2.py`, `marionetas_taberna.py`,
    `marionetas_forja.py`, `marionetas_camino.py`, `marionetas_torre.py` y `marionetas_puertas.py`.
  - `montar_trailer.py imagenes <salida.mp4>`: une los actos.
    - El prólogo y el duelo van seguidos, sin corte.
    - El resto se une con fundidos encadenados, un barrido de decorado y un fundido a blanco.
    - Las transiciones y los recortes se cambian en la lista `ACTOS`.
  - `marionetas_duelo.py`: la primera versión del duelo.
  - `ff_combate.py`, `pixel_*.py`, `hojas.py` y `montar.py`: las pruebas de pixel art y manga, descartadas.
