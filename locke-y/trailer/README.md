# Tráiler del Pokelocke Sword: «La puerta grande»

Tráiler épico del locke: un caballero que perdió contra su rival vuelve a por la revancha. Si gana sale por la puerta
grande; si pierde, a la enfermería. Guion de 6 actos (≈90 s): érase una vez → nadie confía en él → la forja (25 vidas)
→ los 8 obstáculos (gimnasios con su level cap) → la torre con la cara del rival → las dos puertas y el título.

## Estado (2026-12-21)
- **Estilo elegido: pixel art.** Se probó antes un estilo manga en blanco y negro (hojas `01A`-`03` de `imagenes/`),
  pero David lo descartó: los caballeros cambiaban de una viñeta a otra.
- **Hecho:** actos I-II del duelo (llegan los dos, primeros planos, combate, derrota bajo la lluvia).
  - `imagenes/prueba_pixel_firefly.mp4`: la versión actual, con las hojas de Firefly.
  - `imagenes/prueba_pixel.mp4`: la versión con los sprites de PixelLab.
- **Camino actual:** David genera en Firefly hojas de 4x2 fotogramas sobre **verde puro**, subiendo como referencia de
  estilo las imágenes de `imagenes/referencias/`. El script quita el verde, recorta cada viñeta y la monta sobre el
  fondo.
- **Pendiente:**
  - Hojas de los primeros planos de las caras (`ff_cara_heroe.png`, `ff_cara_rival.png`; ahora es un zoom
    provisional).
  - Repetir `ff_combate_C.png`: en esa hoja el rival sale con cuernos y falda morada, distinto de las hojas A y B.
  - Siguientes escenas: la taberna, la forja, los obstáculos, la torre y las puertas. Falta también la música.

## Archivos
- `imagenes/fondo_duelo.png`: fondo del campo de batalla (Firefly). La versión de tormenta se saca por código.
- `imagenes/ff_*.png`: hojas de Firefly.
  - `heroe_andar` y `rival_andar`: el andar de cada caballero.
  - `combate_A`, `combate_B` y `combate_C`: el choque, el intercambio de golpes y la derrota.
- `imagenes/pixel/`: los sprites de PixelLab, descargados.
  - Héroe: andar, correr, tajo, parar, estocada, recibir, espada_rota, derrota y alzar_espada.
  - Rival: espera, tajo, parar y barrido.
  - En PixelLab, héroe `2837d938-e2aa-48bc-9cbd-99a401da3a98` y rival `4de04577-0037-475d-b142-de501286d44e`.
- `imagenes/referencias/`: los dos caballeros sobre verde, para usarlos como referencia de estilo en Firefly.
- `scripts/` (Python con Pillow; ffmpeg de Krita con `h264_qsv`):
  - `ff_combate.py <carpeta imagenes>`: el montaje actual con Firefly. Usa `hojas.py`.
  - `pixel_combate.py <carpeta imagenes/pixel>`: la versión con PixelLab (golpes con imagen congelada, chispas y
    planos cortos).
  - `pixel_duelo.py` y `montar.py`: pruebas anteriores (la primera en pixel art y la del estilo manga).
  - `PressStart2P.ttf`: letra pixel art (licencia OFL, en `PressStart2P_OFL.txt`).
- Todo se dibuja en un lienzo de 320x180 y se amplía x4 sin suavizar (1280x720, 24 fps).
