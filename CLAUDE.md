# Pokémon Ostinato: instrucciones para Claude

Lee primero `recursos/CONTEXTO_CLAUDE.txt`, que es el contexto completo del proyecto.

## Reglas que no se saltan
- **Prohibido abrir el juego** (Game.exe, modo debug, RPG Maker XP o pruebas con ventana) en el PC de David. Todo se comprueba leyendo los `.rxdata` con pkmn-devkit (`C:\Users\david.martinez\pkmn-devkit`), dibujando los mapas con código y con Ruby suelto. El juego lo prueba David.
- Antes de escribir mapas o `Tilesets.rxdata`, RPG Maker tiene que estar cerrado (`tasklist | findstr RPGXP`).
- Los plugins solo se leen de `Data/PluginScripts.rxdata`, que se compila sin abrir el juego. El script está en `recursos/tunel_partes3y4/` y la explicación en la sección 9 de CONTEXTO.
- Todo mapa nuevo necesita `SnapEdges = true` en `PBS/map_metadata.txt` **y** en `Data/map_metadata.dat` (es «lo del negro de los límites del mapa»).

## Túnel de la ruta 4 (mapas 15-18): paso y prioridad (hecho el 2026-10-16)
Los cuatro mapas son una imagen troceada: un tile por casilla, todo en la capa 0. Cada tile es único, así que cambiar su paso o su prioridad en el tileset solo afecta a esa casilla. El script es `recursos/tunel_prioridades/aplicar.rb` (comprueba antes que no se corta ningún camino ni queda un evento sin acceso).
- **Prioridad** (cómo tapa a Kaia): una casilla de la fila `y` con prioridad `p` tapa a Kaia mientras ella esté en la fila `y + p - 1` o más arriba. Kaia mide 64 px y solo asoma a la fila de encima de la suya, así que la parte de arriba de un arco va a **2** (tapa su cabeza cuando está debajo, y no cuando pasa por delante) y las patas del arco, en la misma fila que ella, a **1**.
  - Hecho: mapa 15 (10-13, 2) a 2; mapa 16 (16-19, 3) a 2 y (16, 4) y (19, 4) a 1; mapa 17 (40-41, 16) a 2. En el mapa 18 no hace falta: por la vía de la izquierda Kaia va por delante del andén.
  - Nunca se pone prioridad a una casilla que mezcla suelo y objeto: taparía a Kaia con el suelo también. Esas se bloquean (o habría que separar capas).
- **Paso**: bloqueado lo que era el dibujo de un objeto en una casilla pisable: el poste de la acera y los bidones del canal del 16 (y el agua de (7, 31-33)), el techo del autobús y los postes de abajo del puente del 17, los pies de las tuberías y el techo del vagón del 18.

## Escalera del metro de Sonaja (mapa 45, tileset 59) (hecho el 2026-12-07)
- Túnel (18, escalera 36-39 arriba) → mapa 45 «Escalera metro Sonaja» (25x14, en Z: tramo 1 sube a la izquierda, rellano, tramo 2 sube a la derecha y sale por arriba, fila 0) → Sonaja (44): Kaia aparece dentro de la boca del metro (48-51, 53) y baja sola un paso a la acera (ruta de movimiento en los eventos «SalirASonaja»). Desde Sonaja (48-51, 53) se llega a (16-19, 1) mirando abajo.
- Se probaron una U y una L con salida por abajo: Firefly no sabe dibujar una escalera que «sube» hacia abajo de la pantalla y a David no le gustaron. Descartadas.
- Imagen: el resultado en Z de Firefly a resolución completa (800x448; a píxel 2 se veía pixelada) con los escalones redibujados con código. `recursos/escalera_metro/`: `pixelar.py` → `base_z_800.png` = `escalera_800x448.png`, `trocear.py`, `montar.rb`, `en_z.rb`.
- Efecto de subir escalones (más despacio y un saltito por escalón): `Plugins/Ostinato/047_EscaleraMetro.rb`, busca el mapa por nombre.
- Música: la del túnel («Tunel ruta 4», 80) también en la escalera (David: «aún es túnel»); la de Sonaja entra al salir a la ciudad (mapa 44).
- Sin fundido a negro en ningún paso (túnel ↔ escalera ↔ Sonaja): David no lo quiere. Ojo: el tono a negro de los eventos se quedaba a medias (-153) al llegar a Sonaja y el cartel salía sobre la ciudad a oscuras.

**Actualizacion (2026-12-16):** el mapa 45 es ahora de 33x14 con una imagen nueva de Firefly (`recursos/escalera_metro/montar_nueva.py`): la escalera de salida a Sonaja pasa a x 15-18 (fila 0; los BajarAlMetro del mapa 44 llegan a 15-18, fila 1), la de la izquierda sigue en x 3-6, y hay una escalera nueva a la derecha (x 28-31, filas 9-13) bloqueada y sin destino hasta que exista el mapa del metro.

**Metro de Sonaja (2026-12-16):** la escalera nueva del mapa 45 (x 28-31, filas 9-13) ya baja al mapa 46 «Metro Sonaja» (40x14, tileset 60, `recursos/metro_sonaja/montar_metro.py`): llegas a (19-22, 3) y la unica salida es subir por esa escalera de vuelta al 45 (28-31, 12). La via (filas 11-13) queda libre y sin paso para el tren animado (pendiente).

## Cartel de Ciudad Sonaja (2026-12-07)
- La primera vez que Kaia sale del metro a Sonaja (evento «SalirASonaja» del mapa 45 → `OstCartelSonaja.mostrar`, después del paso a la acera) sale el cartel que David hizo en Krita (`Descargas/taller/letras_sonaja/cartel_sonaja.kra`): cae la guirnalda con rebote, las banderas se balancean, las letras aparecen de izquierda a derecha, y a los 4,5 s todo va marcha atrás. Solo una vez (interruptor local `[44, 0, "Cartel"]`).
- `Plugins/Ostinato/048_CartelSonaja.rb` (por fotogramas, 40 fps); piezas en `Graphics/Titles/CartelSonaja2/` sacadas con `recursos/cartel_sonaja/piezas.py` (del PNG exportado) + `piezas_juego.py`; `animar3.py` es el vídeo de muestra aprobado. Las banderas giran sobre su punto de cuelgue (en el vídeo era una cizalla).
- El cartel viejo (pandereta rodando) quedó en `Graphics/Titles/CartelSonaja/` y en la copia `048_CartelSonaja_viejo_*.rb`.

## Presentacion de Arce (005_Laboratorio) (2026-12-07)
- Habla con la BANDA negra de las demas escenas (046_DialogoBanda); Arce es retrato (`EscArceRet.png`, de `CREDITOS/caras/arce_normal.png`, a tamano real). Kaia y Lira van detras de la banda.
- Fondo `EscFondo.png` = `Descargas/taller/fondo_arce/resultado1.png` de Firefly ampliado tal cual (David pidio la calidad original, no el pixelado por rejilla).
- Tira de Pokemon: `Descargas/taller/tira_pokemon/` (6 tramos de Firefly + 5 objetos delante tapando las juntas, scripts en `recursos/tira_pokemon/`). En el juego `EscTira0..5.png` + `EscTira.txt`; pasa a 5 px por fotograma (40 fps) mientras Arce dice EscTxt02, EscMun00-02, EscTxt03, EscMun03-04 SIN pulsar (cada frase acaba al llegar la tira a su parte).
- Rio con Mudkip: `EscRio.png` + `EscMud/*.png` (frames de dos hojas de Firefly) + `EscMud/ruta.txt` (frame y sitio por fotograma a 40 fps; ATERRIZA y BUCLE). Nada dos vueltas a la derecha de la piedra, salta y se queda respirando en bucle durante EscTxt04-06; luego vuelve al laboratorio.
- Todo va por fotogramas, no por reloj: por reloj daba tirones.
- Fondo de combate `Battlebacks/laboratorio_bg.png` nuevo. Pendiente: alejar la camara con Expandir de Firefly.
- Copias en `%LOCALAPPDATA%\rmxp_motor\copias\`.

## Llegada a Sonaja (2026-12-17)
Lira en la escalera (mapa 45) + combate, la salida a la ciudad, Bombo en la puerta de El Local y los TP del gimnasio: `Plugins/Ostinato/051_SonajaLlegada.rb`, `recursos/sonaja_llegada/montar.py`, frases SonLir/SonLle/SonBom en `recursos/dialogos_ostinato.txt` (y Data/). Interruptores 98 (Lira acompana), 99 (llegada vista) y **100 (El Local abierto; sin el, la puerta del gimnasio solo da «Cerrado»)**. Detalle en CONTEXTO.
