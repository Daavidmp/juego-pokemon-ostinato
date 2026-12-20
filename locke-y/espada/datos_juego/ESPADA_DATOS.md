# Pokémon Espada: todos los datos del juego para Pokelocke Sword

Documento para trabajar **sin el juego delante** (randomizador, vial, lectura de la partida, level caps). Se rehace con `python espada/datos_juego/extraer.py`; los mismos datos, para usarlos desde código, están en `espada/datos_juego/json/`.

## 0. De dónde sale cada cosa (léelo antes de fiarte de un número)

- **El juego que tenemos**: `C:\Users\ASUS\Juegos\Switch\Pokemon Sword\Pokemon Sword.xci` (10,6 GB, sin la actualización: v1.0.0). Title ID **0100ABF008968000** (Espada). Escudo es 01008DB008C2C000. Se juega en Ryujinx 1.4 (Pokelocke lo abre; claves y firmware en `tools/ryujinx/publish/portable`).
- **No se ha podido abrir el .xci** (hactool no se llegó a instalar), así que **ningún número de aquí se ha leído de nuestro .xci**. Salen de:
  - **PKHeX** (`fuente_pkhex/`, GPLv3): estadísticas, tipos, habilidades, MT/DT, movimientos por nivel y huevo, evoluciones, encuentros salvajes de Espada, encuentros fijos/regalos/intercambios, textos en español y la estructura de la partida. PKHeX los saca del propio juego, pero **de la última versión (1.3.2, con los DLC)**: en la v1.0.0 no están los Pokémon ni las zonas de la Isla de la Armadura y las Nieves de la Corona (`dex_isla_armadura` y `dex_corona_nieves` en los json), y algún dato pudo cambiar con los parches.
  - **PokeAPI** (`fuente_pokeapi/`): potencia, precisión, PP y prioridad de los movimientos, con los cambios de Escarlata/Púrpura deshechos para dejarlos como en Espada/Escudo.
  - **WikiDex** (`fuente_wikidex/`): equipos de líderes, rivales y Lionel (los entrenadores no están en PKHeX).
- **Lo que falta y solo sale del .xci**: los entrenadores de verdad (todos, con sus IA y objetos), las tiendas, los objetos del suelo, los regalos con su script y los textos del juego. Para eso hay que sacar el RomFS (ver § 11).
- Nombres: en castellano, como en el juego. En el layout de Pokelocke se usaron los ingleses: Milo = **Percy**, Nessa = **Cathy**, Kabu = **Naboru**, Bea = **Judith**, Opal = **Sally**, Gordie = **Morris**, Piers = **Nerio**, Raihan = **Roy**, Leon = **Lionel**, Hop = **Paul**, Marnie = **Roxy**, Bede = **Berto**, Sonia = **Mary**.
- Lugares: Pueblo Yarda = Postwick, Pueblo Par = Wedgehurst, Ciudad Pistón = Motostoke, Pueblo Hoyuelo = Turffield, Pueblo Amura = Hulbury, Ciudad Artejo = Hammerlocke, Pueblo Ladera = Stow-on-Side, Pueblo Plié = Ballonlea, Pueblo Auriga = Circhester, Pueblo Crampón = Spikemuth, Ciudad Puntera = Wyndon.

## 1. Gimnasios, campeón y level caps

Level cap propuesto = nivel del Pokémon más alto del líder en el combate del gimnasio (WikiDex). El que está ahora en `app/espada.py` (COMBATES) es provisional.

| Líder | En inglés | Dónde | Cap | Equipo (nivel) |
|---|---|---|---|---|
| Percy | Milo | Gimnasio de Pueblo Hoyuelo (Planta) | 20 | Gossifleur 19, Eldegoss 20 |
| Cathy | Nessa | Gimnasio de Pueblo Amura (Agua) | 24 | Goldeen 22, Arrokuda 23, Drednaw 24 |
| Naboru | Kabu | Gimnasio de Ciudad Pistón (Fuego) | 27 | Ninetales 25, Arcanine 25, Centiskorch Gigamax 27 |
| Judith | Bea | Gimnasio de Pueblo Ladera (Lucha, solo Espada) | 36 | Hitmontop 34, Pangoro 34, Sirfetch’d 35, Machamp Gigamax 36 |
| Sally | Opal | Gimnasio de Pueblo Plié (Hada) | 38 | Weezing de Galar 36, Mawile 36, Togekiss 37, Alcremie Gigamax 38 |
| Morris | Gordie | Gimnasio de Pueblo Auriga (Roca, solo Espada) | 42 | Barbaracle 40, Shuckle 40, Stonjourner 41, Coalossal Gigamax 42 |
| Nerio | Piers | Gimnasio de Pueblo Crampón (Siniestro) | 46 | Scrafty 44, Malamar 45, Skuntank 45, Obstagoon 46 |
| Roy | Raihan | Gimnasio de Ciudad Artejo (Dragón) | 48 | Gigalith 46, Flygon 47, Sandaconda 46, Duraludon Gigamax 48 |
| Lionel | Leon | Campeón | 65 | Aegislash 62, Dragapult 62, Haxorus 63, Seismitoad 64, Cinderace 64, Charizard Gigamax 65 |

## 2. Equipos de líderes, rivales y Lionel (WikiDex)

Cada página de WikiDex trae todos los combates del personaje (gimnasio, revanchas del Torneo, etc.). Van en orden de la página; el título es la sección de la que sale.

### Percy (Milo) · Gimnasio de Pueblo Hoyuelo (Planta)

**Combate de gimnasio** · En el combate su Eldegoss será dinamaxizado en la primera oportunidad. Al vencer te entregará la Medalla Planta y la MT Hoja mágica y podrás capturar a los pokémon de nivel 25 e inferior.

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Gossifleur | 19 | Canon, Hoja Mágica, Giro Rápido | Regeneración | Ninguno |
| Eldegoss | 20 | Hoja Mágica, Follaje, Canon | Regeneración | Ninguno |

**Compañero en** · Incursión Dinamax ( Estadio de Hoyuelo ) Él será tu compañero junto con Paul y Nerio para enfrentar a una Tsareena dinamaxizada .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Flapple | 62 | Fuerza G, Pulso Dragón, Danza Dragón, Bomba Germen | Maduración | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Appletun | 62 | Ácido Málico, Pulso Dragón, Defensa Férrea, Canon | Maduración | Ninguno |

**Torneo de campeones** · Percy es uno de los participantes que están en la revancha del torneo de campeones. Flapple podrá gigamaxizar en Pokémon Espada o Appletun podrá gigamaxizar en Pokémon Escudo .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Shiftry | 60 | Hoja Aguda, Golpe Mordaza, Golpe Cuerpo, Sorpresa | Madrugar | Ninguno |
| Eldegoss | 60 | Gigadrenado, Rizo Algodón, Protección, Vozarrón | Regeneración | Ninguno |
| Bellossom | 61 | Día Soleado, Rayo Solar, Bomba Lodo, Fuerza Lunar | Clorofila | Ninguno |
| Cherrim | 61 | Día Soleado, Rayo Solar, Brillo Mágico, Meteorobola | Don floral | Ninguno |
| Flapple Gigamax | 62 | Fuerza G, Carga Dragón, Danza Dragón, Acróbata | Maduración | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Ludicolo | 60 | Bomba Germen, Cascada, Golpe Cuerpo, Sorpresa | Cura lluvia | Ninguno |
| Eldegoss | 60 | Gigadrenado, Rizo Algodón, Protección, Vozarrón | Regeneración | Ninguno |
| Bellossom | 61 | Día Soleado, Rayo Solar, Bomba Lodo, Fuerza Lunar | Clorofila | Ninguno |
| Cherrim | 61 | Día Soleado, Rayo Solar, Brillo Mágico, Meteorobola | Don floral | Ninguno |
| Appletun Gigamax | 62 | Ácido Málico, Pulso Dragón, Defensa Férrea, Recuperación | Sebo | Ninguno |

**Torneo** · Estrellas de Galar Percy aparece como uno de los personajes en el Torneo Estrellas de Galar . Podrá aparecer como uno de tus compañeros al tener 1 victoria o como tu adversario.

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Shiftry | 72 | Hoja Aguda, Golpe Mordaza, Golpe Cuerpo, Sorpresa | Madrugar | Ninguno |
| Cherrim | 73 | Día Soleado, Rayo Solar, Brillo Mágico, Meteorobola | Don floral | Ninguno |
| Flapple Gigamax | 74 | Fuerza G, Carga Dragón, Danza Dragón, Acróbata | Maduración | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Ludicolo | 72 | Bomba Germen, Cascada, Golpe Cuerpo, Sorpresa | Cura lluvia | Ninguno |
| Cherrim | 73 | Día Soleado, Rayo Solar, Brillo Mágico, Meteorobola | Don floral | Ninguno |
| Appletun Gigamax | 74 | Ácido Málico, Pulso Dragón, Defensa Férrea, Recuperación | Sebo | Ninguno |

### Cathy (Nessa) · Gimnasio de Pueblo Amura (Agua)

**En la demo**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Goldeen | 50 | Cornada, Cascada | Desconocida | Ninguno |
| Drednaw | 50 | Hidroariete, Tumba Rocas | Desconocida | Ninguno |

**Combate de gimnasio** · Tiene lugar en el Estadio de Amura . Cathy dinamaxiza a su Drednaw.

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Goldeen | 22 | Hidropulso, Remolino/Torbellino, Cornada, Agilidad | Nado rápido | Ninguno |
| Arrokuda | 23 | Acua Jet, Mordisco, Remolino/Torbellino, Ataque Furia | Nado rápido | Ninguno |
| Drednaw | 24 | Concha Filo, Golpe Cabeza, Mordisco, Pistola Agua | Nado rápido | Ninguno |

**Torneo de finalistas** · Tiene lugar en el Estadio de Puntera .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Golisopod | 51 | Escaramuza, Danza Espada, Hidroariete, Garra Umbría | Retirada | Ninguno |
| Pelipper | 51 | Viento Afín, Respiro, Hidropulso, Tajo Aéreo | Llovizna | Ninguno |
| Seaking | 52 | Megacuerno, Acua Aro, Cascada, Cuerno Certero | Nado rápido | Ninguno |
| Barraskewda | 52 | Taladradora, Hidroariete, Colmillo Hielo, Golpe Mordaza | Nado rápido | Ninguno |
| Drednaw Gigamax | 53 | Hidroariete, Tumba Rocas, Presa Maxilar, Triturar | Caparazón | Ninguno |

**Compañera en** · Incursión Dinamax Cathy actúa como compañera junto a Paul y Nerio en el enfrentamiento contra un Gyarados Dinamax en el Estadio de Amura .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Drednaw | 62 | Hidroariete, Tumba Rocas, Presa Maxilar, Golpe Cuerpo | Caparazón | Ninguno |

**Golisopod ♂ Nv. 60 o 72** · Movimientos Escaramuza Hidroariete Garra umbría Danza espada Habilidad Retirada Objeto Ninguno Pelipper ♂ Nv. 60 o 72 Movimientos Vendaval Viento afín Respiro Hidropulso Habilidad Llovizna Objeto Ninguno Toxapex ♂ Nv. 61 o 73 Movimientos Hi

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Golisopod | 72 | Escaramuza, Hidroariete, Danza Espada, Garra Umbría | Retirada | Ninguno |
| Toxapex | 73 | Búnker, Recuperación, Carga Tóxica, Hidroariete | Ensañamiento | Ninguno |
| Drednaw Gigamax | 74 | Hidroariete, Presa Maxilar, Tumba Rocas, Triturar | Caparazón | Ninguno |

### Naboru (Kabu) · Gimnasio de Ciudad Pistón (Fuego)

**Se le ha visto combatir en su gimnasio junto a un** · Centiskorch , al que es capaz de gigamaxizar . Al vencer te entregará la medalla fuego , la MT38 , Fuego Fatuo y podrás capturar Pokémon de nivel 35 e inferior.

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Ninetales | 25 | Ataque Rápido, Giro Fuego, Fuego Fatuo, Ascuas | Absorbe fuego | Ninguno |
| Arcanine | 25 | Mordisco, Rueda Fuego, Agilidad, Fuego Fatuo | Intimidación | Ninguno |
| Centiskorch Gigamax | 27 | Rueda Fuego, Enrosque, Picadura, Pantalla de Humo | Absorbe fuego | Ninguno |

**Compañero en** · Incursión Dinamax ( Estadio de Pistón ) Él será tu compañero junto con Paul y Nerio para enfrentar a un Torkoal dinamaxizado .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Centiskorch | 62 | Giro Fuego, Triturar, Tijera X | Absorbe fuego | Ninguno |

**Torneo de campeones** · Naboru es uno de los participantes en el torneo de campeones. Su Centiskorch podrá gigamaxizar nuevamente.

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Torkoal | 60 | Golpe Calor, Trampa Rocas, Plancha Corporal, Terremoto | Sequía | Ninguno |
| Ninetales | 60 | Paranormal, Llamarada, Rayo Solar, Ataque Rápido | Absorbe fuego | Ninguno |
| Arcanine | 61 | Velocidad, extrema, Envite Ígneo, Carantoña, Cabeza de Hierro | Intimidación | Ninguno |
| Salazzle | 61 | Lanzallamas, Pulso Dragón, Onda Tóxica, Juego Sucio | Corrosión | Ninguno |
| Centiskorch | 62 | Látigo Ígneo, Plancha, Triturar, Latigazo | Absorbe fuego | Ninguno |

**Torneo** · Estrellas de Galar Naboru es uno de los personajes que participan en el Torneo Estrellas de Galar, lo podras escoger como compañero teniendo 3 victorias o puede ser uno de tus contrincantes. Centiskorch tiene el factor Gigamax .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Torkoal | 72 | Golpe Calor, Trampa Rocas, Plancha Corporal, Terremoto | Sequía | Ninguno |
| Arcanine | 73 | Velocidad, extrema, Envite Ígneo, Carantoña, Cabeza de Hierro | Intimidación | Ninguno |
| Centiskorch Gigamax | 74 | Látigo Ígneo, Plancha, Triturar, Latigazo | Absorbe fuego | Ninguno |

### Judith (Bea) · Gimnasio de Pueblo Ladera (Lucha, solo Espada)

**Combate de gimnasio** · Tiene lugar en el Estadio de Ladera .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Hitmontop | 34 | Triple Patada, Ataque Rápido, Contraataque, Desquite | Experto | Ninguno |
| Pangoro | 34 | Puño Bala, Llave Giro, Tajo Umbrío, Avivar | Rompemoldes | Ninguno |
| Sirfetch’d | 35 | Detección, Danza Espada, Giro Vil, Desquite | Impasible | Ninguno |
| Machamp Gigamax | 36 | Cara Susto, Desquite, Desarme, Fuerza | Agallas | Ninguno |

**En el** · Torneo de finalistas Tiene lugar en el Estadio de Puntera .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Hawlucha | 52 | Plancha Voladora, Patada Salto, alta, Bote | Flexibilidad | Ninguno |
| Grapploct | 52 | Octopresa, Sumisión, Atadura, Megapuño | Flexibilidad | Ninguno |
| Sirfetch’d | 53 | Hoja Aguda, Atizar, Demolición, Giro Vil | Impasible | Ninguno |
| Falinks | 53 | Bastión Final, Corpulencia, A Bocajarro, Tumba Rocas | Armadura batalla | Ninguno |
| Machamp Gigamax | 54 | Tajo Cruzado, Desquite, Puño Fuego, Fuerza | Agallas | Ninguno |

**Torneo de campeones** · Judith es una de los participantes en el torneo de campeones. Su Machamp se gigamaxiza nuevamente.

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Hawlucha | 60 | Plancha Voladora, Patada Salto, alta, Danza Espada, Puya Nociva | Flexibilidad | Ninguno |
| Grapploct | 60 | Octopresa, Detección, Hidroariete, A Bocajarro | Flexibilidad | Ninguno |
| Sirfetch’d | 61 | Hoja Aguda, Asalto Estelar, Desarme, Escaramuza | Impasible | Ninguno |
| Falinks | 61 | Bastión Final, Megacuerno, A Bocajarro, Golpe Mordaza | Armadura batalla | Ninguno |
| Machamp Gigamax | 62 | Puño Fuego, Desarme, Tajo Cruzado, Puño Hielo | Agallas | Ninguno |

**Torneo** · Estrellas de Galar Judith es uno de los personajes que participan en el Torneo Estrellas de Galar en el Estadio de Puntera , de nuevo solo en Pokémon Espada. Se desbloquea para seleccionarla como compañera tras 3 victorias en el torneo.

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Hawlucha | 72 | Plancha Voladora, Danza Espada, Patada Salto, alta, Puya Nociva | Flexibilidad | Ninguno |
| Falinks | 73 | Bastión Final, Megacuerno, A Bocajarro, Golpe Mordaza | Armadura batalla | Ninguno |
| Machamp Gigamax | 74 | Puño Fuego, Desarme, Tajo Cruzado, Puño Hielo | Agallas | Ninguno |

### Sally (Opal) · Gimnasio de Pueblo Plié (Hada)

**Combate de gimnasio** · Tiene lugar en el Estadio de Plié

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Weezing de Galar | 36 | Residuos, Viento Feérico, Placaje | Levitación | Ninguno |
| Mawile | 36 | Triturar, Beso Drenaje, Defensa Férrea, Impresionar | Intimidación | Ninguno |
| Togekiss | 37 | Tajo Aéreo, Beso Drenaje, Poder Pasado | Entusiasmo | Ninguno |
| Alcremie Gigamax | 38 | Beso Drenaje, Armadura Ácida, Beso Dulce | Velo dulce | Ninguno |

**Torneo** · Estrellas de Galar Sally es uno de los personajes que participan en el Torneo Estrellas de Galar en el Estadio de Puntera .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Weezing de Galar | 68 | Carga Tóxica, Protección, Cautivapor, Tóxico | Levitación | Ninguno |
| Togekiss | 69 | Tajo Aéreo, Reflejo, Brillo Mágico, Llama Embrujada | Entusiasmo | Ninguno |
| Alcremie Gigamax | 70 | Beso Drenaje, Armadura Ácida, Psíquico, Decoración | Velo dulce | Ninguno |

### Morris (Gordie) · Gimnasio de Pueblo Auriga (Roca, solo Espada)

**Primer** · Combate Tiene lugar en el Estadio de Auriga . Su Coalossal posee factor Gigamax . Al vencer te entrega la Medalla Roca y la MT48 Tumba rocas .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Barbaracle | 40 | Rompecoraza, Tumba Rocas, Concha Filo | Garra dura | Ninguno |
| Shuckle | 40 | Tumba Rocas, Isofuerza, Roca Afilada, Estoicismo | Respondón | Ninguno |
| Stonjourner | 41 | Tumba Rocas, Golpe Cuerpo, Trampa Rocas, Zona Extraña | Fuente energía | Ninguno |
| Coalossal Gigamax | 42 | Tumba Rocas, Trampa Rocas, Golpe Calor, Alquitranazo | Combustible | Ninguno |

**Segundo** · Combate Junto a los demás líderes de gimnasio, Morris es uno de los posibles entrenadores que participan en el torneo de la Liga Pokémon tras completar la historia principal.

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Barbaracle | 60 | Rompecoraza, Roca Afilada, Hidroariete, Terremoto | Garra dura | Ninguno |
| Shuckle | 60 | Tumba Rocas, Red Viscosa, Trampa Rocas, Bilis | Respondón | Ninguno |
| Stonjourner | 61 | Tumba Rocas, Plancha Corporal, Trampa Rocas, Zona Extraña | Fuente energía | Ninguno |
| Tyranitar | 61 | Roca Afilada, Triturar, Plancha Corporal, Puño Hielo | Chorro arena | Ninguno |
| Coalossal Gigamax | 62 | Roca Afilada, Terremoto, Envite Ígneo, Alquitranazo | Combustible | Ninguno |

**Torneo** · Estrellas de Galar Morris es uno de los personajes que participan en el Torneo Estrellas de Galar . Se puede escoger como compañero teniendo 4 victorias.

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Shuckle | 72 | Red Viscosa, Trampa Rocas, Bilis, Tumba Rocas | Respondón | Ninguno |
| Tyranitar | 73 | Triturar, Roca Afilada, Plancha Corporal, Puño Hielo | Chorro Arena | Ninguno |
| Coalossal Gigamax | 74 | Alquitranazo, Terremoto, Envite Ígneo, Roca Afilada | Combustible | Ninguno |

### Nerio (Piers) · Gimnasio de Pueblo Crampón (Siniestro)

**Combate de gimnasio** · Tiene lugar en el Gimnasio de Pueblo Crampón . Durante la batalla irá cantando algunas características de sus Pokémon, tales como sus ataques o habilidades. Su equipo es:

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Scrafty | 44 | Sorpresa, Ataque Arena, Demolición, Vendetta | Intimidación | Ninguno |
| Malamar | 45 | Vendetta, Tajo Umbrío, Juego Sucio, Psicocorte | Respondón | Ninguno |
| Skuntank | 45 | Golpe Bajo, Chirrido, Tóxico, Alarido | Detonación | Ninguno |
| Obstagoon | 46 | Obstrucción, Golpe Mordaza, Contraataque, Garra Umbría | Audaz | Ninguno |

**Como compañero de incursiones** · Dinamax Nerio actúa como compañero en Incursiones Dinamax en los estadios de Hoyuelo , Amura y Pistón . Usa únicamente a su Obstagoon.

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Obstagoon | 62 | Alarido, Golpe Mordaza, Tajo Cruzado, Garra Umbría | Audaz | Ninguno |

**Torneo de campeones** · Nerio es uno de los participantes del torneo de campeones y, a diferencia del resto, no usa la energía Dinamax ni Gigamax en ningún combate. Su equipo se conforma de:

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Scrafty | 60 | Vendetta, Demolición, Ataque Arena, Sorpresa | Intimidación | Ninguno |
| Malamar | 60 | Juego Sucio, Tajo Umbrío, Vendetta, Psicocorte | Respondón | Ninguno |
| Skuntank | 61 | Golpe Bajo, Tóxico, Chirrido, Alarido | Detonación | Ninguno |
| Toxtricity | 61 | Amplificador, Mofa, Bomba Lodo, Trampa Venenosa | Punk rock | Ninguno |
| Obstagoon | 62 | Golpe Mordaza, Obstrucción, Contraataque, Garra Umbría | Audaz | Ninguno |

**Torneo** · Estrellas de Galar Nerio es uno de los personajes que participan en el Torneo Estrellas de Galar , lo podrás escoger como compañero luego de acumular algunas victorias o también puede ser uno de tus contrincantes compitiendo junto a Percy ,

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Skuntank | 73 | Golpe Bajo, Chirrido, Tóxico, Alarido | Detonación | Ninguno |
| Toxtricity | 72 | Amplificador, Bomba Lodo, Mofa, Trampa Venenosa | Punk rock | Ninguno |
| Obstagoon | 74 | Obstrucción, Golpe Mordaza, Contraataque, Garra Umbría | Audaz | Ninguno |

### Roy (Raihan) · Gimnasio de Ciudad Artejo (Dragón)

**Combate de gimnasio** · Tiene lugar en el Estadio de Artejo . Este combate se realiza en la modalidad de combate doble . Su Duraludon posee factor Gigamax y lo activará en combate.

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Gigalith | 46 | Trampa Rocas, Pedrada, Bucle Arena, Plancha Corporal | Chorro arena | Ninguno |
| Flygon | 47 | Puño Trueno, Ala de Acero, Triturar, Vasto Impacto | Levitación | Ninguno |
| Sandaconda | 46 | Colmillo Ígneo, Protección, Tierra Viva, Deslumbrar | Expulsarena | Ninguno |
| Duraludon Gigamax | 48 | Roca Afilada, Cabeza de Hierro, Vasto Impacto, Plancha Corporal | Metal pesado | Ninguno |

**En el** · Torneo de finalistas Tiene lugar en el Estadio de Puntera . Su Duraludon posee factor Gigamax y lo activará en combate.

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Torkoal | 53 | Bostezo, Rayo Solar, Humareda, Plancha Corporal | Sequía | Ninguno |
| Goodra | 54 | Danza Lluvia, Agua Lodosa, Surf, Trueno | Herbívoro | Ninguno |
| Turtonator | 54 | Día Soleado, Coraza Trampa, Pulso Dragón, Llamarada | Caparazón | Ninguno |
| Flygon | 54 | Terremoto, Triturar, Garra Dragón, Tormenta, de, arena | Levitación | Ninguno |
| Duraludon Gigamax | 55 | Plancha Corporal, Garra Dragón, Roca Afilada, Cabeza de Hierro | Metal liviano | Ninguno |

**Torkoal ♂ Nv. 60/74** · Movimientos Giro bola Rayo solar Humareda Plancha corporal Habilidad Sequía Objeto Ninguno Goodra ♀ Nv. 60/74 Movimientos Danza lluvia Hidrobomba Bomba lodo Trueno Habilidad Herbívoro Objeto Ninguno Turtonator ♂ Nv. 61/75 Movimientos Día so

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Flygon | 75 | Tormenta Arena, Garra Dragón, Terremoto, Triturar | Levitación | Ninguno |
| Goodra | 74 | Gota Vital, Trueno, Hidrobomba, Bomba Lodo | Herbívoro | Ninguno |
| Duraludon Gigamax | 76 | Garra Dragón, Cabeza de Hierro, Roca Afilada, Plancha Corporal | Metal liviano | Ninguno |

### Lionel (Leon) · Campeón

**Copa de** · Campeones

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Aegislash | 62 | Foco, Resplandor, Bola Sombra, Espada Santa, Escudo Real | Cambio táctico | Ninguno |
| Dragapult | 62 | Dragoaliento, Bola Sombra, Lanzallamas, Rayo | Cuerpo puro | Ninguno |
| Haxorus | 63 | Enfado, Terremoto, Cola Férrea, Puya Nociva | Rompemoldes | Ninguno |
| Seismitoad | 64 | Hidroariete, Terremoto, Puño Drenaje, Tóxico | Absorbe agua | Ninguno |
| Cinderace | 64 | Balón Ígneo, Amago, Acróbata, Ataque Rápido | Mar llamas | Ninguno |
| Charizard Gigamax | 65 | Llamarada, Tajo Aéreo, Rayo Solar, Poder Pasado | Mar llamas | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Aegislash | 62 | Foco, Resplandor, Bola Sombra, Espada Santa, Escudo Real | Cambio táctico | Ninguno |
| Dragapult | 62 | Dragoaliento, Bola Sombra, Lanzallamas, Rayo | Cuerpo puro | Ninguno |
| Haxorus | 63 | Enfado, Terremoto, Cola Férrea, Puya Nociva | Rompemoldes | Ninguno |
| Mr. Rime | 64 | Liofilización, Psíquico, Rayo, Danza Caos | Tumbos | Ninguno |
| Inteleon | 64 | Disparo Certero, Pulso Umbrío, Disparo Lodo, Ojos Llorosos | Torrente | Ninguno |
| Charizard Gigamax | 65 | Llamarada, Tajo Aéreo, Rayo Solar, Poder Pasado | Mar llamas | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Aegislash | 62 | Foco, Resplandor, Bola Sombra, Espada Santa, Escudo Real | Cambio táctico | Ninguno |
| Dragapult | 62 | Dragoaliento, Bola Sombra, Lanzallamas, Rayo | Cuerpo puro | Ninguno |
| Haxorus | 63 | Enfado, Terremoto, Cola Férrea, Puya Nociva | Rompemoldes | Ninguno |
| Rhyperior | 64 | Terremoto, Roca Afilada, Megacuerno, Golpe Calor | Roca sólida | Ninguno |
| Rillaboom | 64 | Batería Asalto, Desarme, Fuerza Equina, Esfuerzo | Espesura | Ninguno |
| Charizard Gigamax | 65 | Llamarada, Tajo Aéreo, Rayo Solar, Poder Pasado | Mar llamas | Ninguno |

**Torre** · Batalla Lionel solo aparece en los combates individuales y elegirá 3 Pokémon en cada nivel para los enfrentamientos. En ningún caso repite Pokémon ni objetos en cada equipo y siempre lleva a Charizard Gigamax como uno de sus Pokémon, aunque

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Charizard Gigamax / | 50 | Voto Fuego, Tajo Aéreo, Pulso Dragón, Fuego Fatuo | Mar llamas | Baya Alcho |
| Rhyperior / | 50 | Terremoto, Pulimento, Pedrada, Carga Dragón | Pararrayos | Seguro |
| Seismitoad / | 50 | Danza Lluvia, Meteorobola, Disparo Lodo, Bilis | Absorbe agua | Roca lluvia |
| Haxorus / | 50 | Vasto Impacto, Avalancha, Malicioso, Alarido | Rivalidad | Periscopio |
| Aegislash / | 50 | Escudo Real, Danza Espada, Sombra Vil, Cabeza de Hierro | Cambio táctico | Baya Zidra |
| Rillaboom / | 50 | Voto Planta, Tierra Viva, Onda Certera, Alarido | Espesura | Chaleco asalto |
| Cinderace / | 50 | Voto Fuego, Bola Sombra, Onda Certera, Bola Voltio | Mar llamas | Pañuelo elección |
| Inteleon / | 50 | Voto Agua, Bola Sombra, Disparo Lodo, Ventisca | Torrente | Cinta |
| Mr. Rime / | 50 | Sorpresa, Liofilización, Relajo, Psíquico | Tumbos | Casco dentado |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Charizard Gigamax / | 50 | Onda Ígnea, Tajo Aéreo, Pulso Dragón, Protección | Mar llamas | Baya Alcho |
| Rhyperior / | 50 | Pulimento, Pedrada, Terremoto, Carga Dragón | Pararrayos | Seguro |
| Rhyperior / | 50 | Avalancha, Fuerza Equina, Puño Hielo, Protección | Pararrayos | Baya Pasio |
| Seismitoad / | 50 | Danza Lluvia, Meteorobola, Disparo Lodo, Bilis | Absorbe agua | Roca lluvia |
| Seismitoad / | 50 | Tóxico, Bote, Puño Drenaje, Protección | Absorbe agua | Raíz grande |
| Haxorus / | 50 | Vasto Impacto, Avalancha, Malicioso, Alarido | Rivalidad | Periscopio |
| Haxorus / | 50 | Atracción, Enfado, Terremoto, Puya Nociva | Rivalidad | Baya Ziuela |
| Aegislash / | 50 | Escudo Real, Danza Espada, Sombra Vil, Cabeza de Hierro | Cambio táctico | Baya Zidra |
| Aegislash / | 50 | Espada Santa, Bola Sombra, Sombra Vil, Foco, Resplandor | Cambio táctico | Chaleco asalto |
| Rillaboom / | 50 | Voto Planta, Tierra Viva, Onda Certera, Alarido | Espesura | Chaleco asalto |
| Rillaboom / | 50 | Protección, Puño Drenaje, Danza Espada, Drenadoras | Espesura | Restos |
| Cinderace / | 50 | Voto Fuego, Bola Sombra, Onda Certera, Bola Voltio | Mar llamas | Pañuelo elección |
| Cinderace / | 50 | Patada Ígnea, Amago, Foco Energía, Golpe Bajo | Mar llamas | Banda |
| Inteleon / | 50 | Voto Agua, Bola Sombra, Disparo Lodo, Ventisca | Torrente | Cinta |
| Inteleon / | 50 | Agua Lodosa, Bola Sombra, Relevo, Doble Equipo | Torrente | Polvo brillo |
| Mr. Rime / | 50 | Sorpresa, Liofilización, Relajo, Psíquico | Tumbos | Casco dentado |
| Mr. Rime / | 50 | Viento Hielo, Brillo Mágico, Psíquico, Campo Psíquico | Tumbos | Cubresuelos |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Charizard Gigamax / | 50 | Voto Fuego, Tajo Aéreo, Pulso Dragón, Protección | Mar llamas | Baya Alcho |
| Rhyperior / | 50 | Avalancha, Fuerza Equina, Puño Hielo, Protección | Pararrayos | Baya Pasio |
| Rhyperior / | 50 | Avalancha, Fuerza Equina, Puño Trueno, Protección | Pararrayos | Baya Tamar |
| Seismitoad / | 50 | Tóxico, Bote, Puño Drenaje, Protección | Nado rápido | Raíz grande |
| Seismitoad / | 50 | Onda Tóxica, Agua Lodosa, Onda Certera, Tierra Viva | Nado rápido | Baya Tamar |
| Haxorus / | 50 | Atracción, Enfado, Terremoto, Puya Nociva | Rivalidad | Baya Ziuela |
| Haxorus / | 50 | Danza Dragón, Golpe Bis, Inversión, Avalancha | Rivalidad | Banda |
| Aegislash / | 50 | Espada Santa, Bola Sombra, Sombra Vil, Foco, Resplandor | Cambio táctico | Chaleco asalto |
| Aegislash / | 50 | Escudo Real, Bola Sombra, Tajo Aéreo, Foco, Resplandor | Cambio táctico | Seguro |
| Rillaboom / | 50 | Protección, Puño Drenaje, Danza Espada, Drenadoras | Espesura | Restos |
| Rillaboom / | 50 | Batería Asalto, Fuerza Equina, Lariat Oscuro, Golpe Cuerpo | Espesura | Vidasfera |
| Cinderace / | 50 | Patada Ígnea, Amago, Foco Energía, Golpe Bajo | Mar llamas | Banda |
| Cinderace / | 50 | Doble Patada, Colmillo Ígneo, Cabezazo Zen, Cabeza de Hierro | Mar llamas | Roca del rey |
| Inteleon / | 50 | Agua Lodosa, Bola Sombra, Relevo, Doble Equipo | Torrente | Polvo brillo |
| Inteleon / | 50 | Golpe Bajo, Cascada, Carámbano, Aguijón Letal | Torrente | Chaleco asalto |
| Mr. Rime / | 50 | Viento Hielo, Brillo Mágico, Psíquico, Campo Psíquico | Tumbos | Cubresuelos |
| Mr. Rime / | 50 | Sorpresa, Canto, helado, Golpe Bajo, Cabezazo Zen | Tumbos | Vidasfera |
| Dragapult / | 50 | Dracoflechas, Psicocolmillo, Golpe Bajo, Acróbata | Allanamiento | Baya Lichi |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Charizard Gigamax / | 50 | Onda Ígnea, Rayo Solar, Vendaval, Hiperrayo | Mar llamas | Baya Alcho |
| Rhyperior / | 50 | Avalancha, Fuerza Equina, Puño Trueno, Protección | Pararrayos | Baya Tamar |
| Rhyperior / | 50 | Terremoto, Roca Afilada, Alud, Machada | Pararrayos | Chaleco asalto |
| Seismitoad / | 50 | Onda Tóxica, Agua Lodosa, Onda Certera, Tierra Viva | Nado rápido | Baya Tamar |
| Seismitoad / | 50 | Hidroariete, Latigazo, Terremoto, Puño Drenaje | Nado rápido | Vidasfera |
| Haxorus / | 50 | Danza Dragón, Golpe Bis, Inversión, Avalancha | Rivalidad | Banda |
| Haxorus / | 50 | Escaramuza, Golpe Bis, A Bocajarro, Avalancha | Rivalidad | Vidasfera |
| Aegislash / | 50 | Escudo Real, Bola Sombra, Tajo Aéreo, Foco, Resplandor | Cambio táctico | Seguro |
| Aegislash / | 50 | Escudo Real, Sombra Vil, Psicocorte, Espada Santa | Cambio táctico | Vidasfera |
| Rillaboom / | 50 | Batería Asalto, Fuerza Equina, Lariat Oscuro, Golpe Cuerpo | Espesura | Vidasfera |
| Rillaboom / | 50 | Mazazo, Ida y Vuelta, Fuerza Bruta, Sorpresa | Espesura | Mochila escape |
| Cinderace / | 50 | Doble Patada, Colmillo Ígneo, Cabezazo Zen, Cabeza de Hierro | Mar llamas | Roca del rey |
| Cinderace / | 50 | Doble Filo, Balón Ígneo, Patada Salto, alta, Golpe Bajo | Mar llamas | Vidasfera |
| Inteleon / | 50 | Golpe Bajo, Cascada, Carámbano, Aguijón Letal | Torrente | Chaleco asalto |
| Inteleon / | 50 | Disparo Certero, Tajo Aéreo, Pulso Umbrío, Foco Energía | Torrente | Banda |
| Mr. Rime / | 50 | Sorpresa, Canto, helado, Golpe Bajo, Cabezazo Zen | Tumbos | Vidasfera |
| Mr. Rime / | 50 | Hierba Lazo, Psíquico, Ventisca, Trueno | Tumbos | Cinta |
| Dragapult / | 50 | Dracoflechas, Psicocolmillo, Golpe Bajo, Acróbata | Allanamiento | Baya Lichi |
| Dragapult / | 50 | Cometa Draco, Escaldar, Bola Sombra, Ida y Vuelta | Allanamiento | Botón escape |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Charizard Gigamax / | 50 | Llamarada, Rayo Solar, Vendaval, Meteorobola | Mar llamas | Baya Alcho |
| Rhyperior / | 50 | Pulimento, Pedrada, Terremoto, Carga Dragón | Pararrayos | Seguro |
| Rhyperior / | 50 | Avalancha, Fuerza Equina, Puño Hielo, Protección | Pararrayos | Baya Pasio |
| Rhyperior / | 50 | Avalancha, Fuerza Equina, Puño Trueno, Protección | Pararrayos | Baya Tamar |
| Rhyperior / | 50 | Terremoto, Roca Afilada, Alud, Machada | Pararrayos | Chaleco asalto |
| Seismitoad / | 50 | Danza Lluvia, Meteorobola, Disparo Lodo, Bilis | Nado rápido | Roca lluvia |
| Seismitoad / | 50 | Tóxico, Bote, Puño Drenaje, Protección | Nado rápido | Raíz grande |
| Seismitoad / | 50 | Onda Tóxica, Agua Lodosa, Onda Certera, Tierra Viva | Nado rápido | Baya Tamar |
| Seismitoad / | 50 | Hidroariete, Latigazo, Terremoto, Puño Drenaje | Nado rápido | Vidasfera |
| Haxorus / | 50 | Vasto Impacto, Avalancha, Malicioso, Alarido | Rivalidad | Periscopio |
| Haxorus / | 50 | Atracción, Enfado, Terremoto, Puya Nociva | Rivalidad | Baya Ziuela |
| Haxorus / | 50 | Danza Dragón, Golpe Bis, Inversión, Avalancha | Rivalidad | Banda |
| Haxorus / | 50 | Escaramuza, Golpe Bis, A Bocajarro, Avalancha | Rivalidad | Vidasfera |
| Aegislash / | 50 | Escudo Real, Danza Espada, Sombra Vil, Cabeza de Hierro | Cambio táctico | Baya Zidra |
| Aegislash / | 50 | Espada Santa, Bola Sombra, Sombra Vil, Foco, Resplandor | Cambio táctico | Chaleco asalto |
| Aegislash / | 50 | Escudo Real, Bola Sombra, Tajo Aéreo | Cambio táctico | Seguro |
| Aegislash / | 50 | Escudo Real, Sombra Vil, Psicocorte, Espada Santa | Cambio táctico | Vidasfera |
| Rillaboom / | 50 | Voto Planta, Tierra Viva, Onda Certera, Alarido | Espesura | Chaleco asalto |
| Rillaboom / | 50 | Protección, Puño Drenaje, Danza Espada, Drenadoras | Espesura | Restos |
| Rillaboom / | 50 | Batería Asalto, Fuerza Equina, Lariat Oscuro, Golpe Cuerpo | Espesura | Vidasfera |
| Rillaboom / | 50 | Mazazo, Ida y Vuelta, Fuerza Bruta, Sorpresa | Espesura | Mochila escape |
| Cinderace / | 50 | Voto Fuego, Bola Sombra, Onda Certera, Bola Voltio | Mar llamas | Pañuelo elección |
| Cinderace / | 50 | Patada Ígnea, Amago, Foco Energía, Golpe Bajo | Mar llamas | Banda |
| Cinderace / | 50 | Doble Patada, Colmillo Ígneo, Cabezazo Zen, Cabeza de Hierro | Mar llamas | Roca del rey |
| Cinderace / | 50 | Doble Filo, Balón Ígneo, Patada Salto, alta, Golpe Bajo | Mar llamas | Vidasfera |
| Inteleon / | 50 | Voto Agua, Bola Sombra, Disparo Lodo, Ventisca | Torrente | Cinta |
| Inteleon / | 50 | Agua Lodosa, Bola Sombra, Relevo, Doble Equipo | Torrente | Polvo brillo |
| Inteleon / | 50 | Golpe Bajo, Cascada, Carámbano, Aguijón Letal | Torrente | Chaleco asalto |
| Inteleon / | 50 | Disparo Certero, Tajo Aéreo, Pulso Umbrío, Foco Energía | Torrente | Banda |
| Mr. Rime / | 50 | Sorpresa, Liofilización, Relajo, Psíquico | Tumbos | Casco dentado |
| Mr. Rime / | 50 | Viento Hielo, Brillo Mágico, Psíquico, Campo Psíquico | Tumbos | Cubresuelos |
| Mr. Rime / | 50 | Sorpresa, Canto, helado, Golpe Bajo, Cabezazo Zen | Tumbos | Vidasfera |
| Mr. Rime / | 50 | Hierba Lazo, Psíquico, Ventisca, Trueno | Tumbos | Cinta |
| Dragapult / | 50 | Dracoflechas, Psicocolmillo, Golpe Bajo, Acróbata | Allanamiento | Baya Lichi |
| Dragapult / | 50 | Cometa Draco, Escaldar, Bola Sombra, Ida y Vuelta | Allanamiento | Botón escape |

**Torneos de liga** · Lionel puede ser uno de los participantes a combatir en los torneos de liga del Estadio de Puntera . El jugador solo podrá invitarlo a participar tras derrotarlo en la Torre Batalla .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Aegislash | 69 | Escudo Real, Bola Sombra, Espada Santa, Metaláser | Cambio táctico | Ninguno |
| Dragapult | 68 | Bola Sombra, Lanzallamas, Rayo, Cometa Draco | Cuerpo puro | Ninguno |
| Seismitoad | 69 | Tóxico, Puño Drenaje, Hidroariete, Terremoto | Absorbe agua | Ninguno |
| Cinderace | 70 | Balón Ígneo, Amago, Acróbata, Ataque Rápido | Mar llamas | Ninguno |
| Charizard Gigamax | 70 | Llamarada, Tajo Aéreo, Rayo Solar, Poder Pasado | Mar llamas | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Aegislash | 69 | Escudo Real, Bola Sombra, Espada Santa, Metaláser | Cambio táctico | Ninguno |
| Dragapult | 68 | Bola Sombra, Lanzallamas, Rayo, Cometa Draco | Cuerpo puro | Ninguno |
| Mr. Rime | 69 | Liofilización, Psíquico, Rayo, Danza Caos | Tumbos | Ninguno |
| Inteleon | 70 | Disparo Certero, Pulso Umbrío, Disparo Lodo, Ojos Llorosos | Torrente | Ninguno |
| Charizard Gigamax | 70 | Llamarada, Tajo Aéreo, Rayo Solar, Poder Pasado | Mar llamas | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Aegislash | 69 | Escudo Real, Bola Sombra, Espada Santa, Metaláser | Cambio táctico | Ninguno |
| Dragapult | 68 | Bola Sombra, Lanzallamas, Rayo, Cometa Draco | Cuerpo puro | Ninguno |
| Rhyperior | 69 | Terremoto, Roca Afilada, Megacuerno, Golpe Calor | Roca sólida | Ninguno |
| Rillaboom | 70 | Batería Asalto, Desarme, Fuerza Equina, Esfuerzo | Espesura | Ninguno |
| Charizard Gigamax | 70 | Llamarada, Tajo Aéreo, Rayo Solar, Poder Pasado | Mar llamas | Ninguno |

**Torneo** · Estrellas de Galar Lionel es uno de los personajes que participan en el Torneo Estrellas de Galar .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Aegislash | 80 | Escudo Real, Bola Sombra, Espada Santa, Metaláser | Cambio táctico | Ninguno |
| Dragapult | 78 | Bola Sombra, Lanzallamas, Rayo, Cometa Draco | Cuerpo puro | Ninguno |
| Charizard Gigamax | 80 | Llamarada, Tajo Aéreo, Rayo Solar, Poder Pasado | Mar llamas | Ninguno |

### Paul (Hop) · Rival

**Paul tiene un** · Wooloo y además, escogerá al inicial que esté en desventaja contra el elegido por el jugador. Primer combate Tiene lugar en Pueblo Yarda tras recibir el Pokémon inicial.

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Wooloo | 3 | Placaje | Fuga | Ninguno |
| Sobble | 5 | Destructor, Gruñido | Torrente | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Wooloo | 3 | Placaje | Fuga | Ninguno |
| Grookey | 5 | Arañazo, Gruñido | Espesura | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Wooloo | 3 | Placaje | Fuga | Ninguno |
| Scorbunny | 5 | Placaje, Gruñido | Mar llamas | Ninguno |

**Segundo combate** · Tiene lugar en la casa de la Profesora Magnolia en la Ruta 2 .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Wooloo | 6 | Placaje, Gruñido | Fuga | Ninguno |
| Rookidee | 5 | Malicioso, Picotazo | Nerviosismo | Ninguno |
| Sobble | 8 | Destructor, Gruñido, Pistola Agua | Torrente | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Wooloo | 6 | Placaje, Gruñido | Fuga | Ninguno |
| Rookidee | 5 | Malicioso, Picotazo | Nerviosismo | Ninguno |
| Grookey | 8 | Arañazo, Gruñido, Punzada Rama | Espesura | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Wooloo | 6 | Placaje, Gruñido | Fuga | Ninguno |
| Rookidee | 5 | Malicioso, Picotazo | Nerviosismo | Ninguno |
| Scorbunny | 8 | Placaje, Gruñido, Ascuas | Mar llamas | Ninguno |

**Tercer combate** · Tiene lugar en Ciudad Pistón .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Wooloo | 11 | Placaje, Gruñido | Fuga | Ninguno |
| Rookidee | 12 | Picotazo, Malicioso | Nerviosismo | Ninguno |
| Sobble | 14 | Destructor, Gruñido, Atadura, Pistola Agua | Torrente | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Wooloo | 11 | Placaje, Gruñido | Fuga | Ninguno |
| Rookidee | 12 | Picotazo, Malicioso | Nerviosismo | Ninguno |
| Grookey | 14 | Arañazo, Gruñido, Mofa, Punzada Rama | Espesura | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Wooloo | 11 | Placaje, Gruñido | Fuga | Ninguno |
| Rookidee | 12 | Picotazo, Malicioso | Nerviosismo | Ninguno |
| Scorbunny | 14 | Placaje, Gruñido, Ataque Rápido, Ascuas | Mar llamas | Ninguno |

**Cuarto combate** · Tiene lugar en el puente de la Ruta 5 .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Wooloo | 18 | Placaje, Gruñido, Doble Patada, Rizo Defensa | Fuga | Ninguno |
| Corvisquire | 19 | Picotazo, Ataque Furia, Picoteo, Malicioso | Nerviosismo | Ninguno |
| Drizzile | 21 | Canon, Gruñido, Hidropulso, Atadura | Torrente | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Wooloo | 18 | Placaje, Gruñido, Doble Patada, Rizo Defensa | Fuga | Ninguno |
| Corvisquire | 19 | Picotazo, Ataque Furia, Picoteo, Malicioso | Nerviosismo | Ninguno |
| Thwackey | 21 | Hoja Afilada, Doble Golpe, Canon, Chirrido | Espesura | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Wooloo | 18 | Placaje, Gruñido, Doble Patada, Rizo Defensa | Fuga | Ninguno |
| Corvisquire | 19 | Picotazo, Ataque Furia, Picoteo, Malicioso | Nerviosismo | Ninguno |
| Raboot | 21 | Canon, Gruñido, Doble Patada, Nitrocarga | Mar llamas | Ninguno |

**Quinto combate** · Tiene lugar en Pueblo Ladera :

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Cramorant | 28 | Picoteo, Buceo, Ataque Furia | Tragamisil | Ninguno |
| Toxel | 29 | Moflete Estático, Ojos Llorosos, Ácido, Azote | Electricidad | Ninguno |
| Drizzile | 33 | Hidropulso, Golpe Bajo, Canon, Ojos Llorosos | Torrente | Ninguno |
| Silicobra | 30 | Giro Vil, Excavar, Deslumbrar | Mudar | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Cramorant | 29 | Picoteo, Buceo, Ataque Furia | Tragamisil | Ninguno |
| Toxel | 29 | Moflete Estático, Ojos Llorosos, Ácido, Azote | Electricidad | Ninguno |
| Thwackey | 33 | Chirrido, Canon, Hoja Afilada, Desarme | Espesura | Ninguno |
| Silicobra | 30 | Giro Vil, Excavar, Deslumbrar | Mudar | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Cramorant | 29 | Picoteo, Buceo, Ataque Furia | Tragamisil | Ninguno |
| Toxel | 29 | Moflete Estático, Ojos Llorosos, Ácido, Azote | Electricidad | Ninguno |
| Raboot | 33 | Nitrocarga, Agilidad, Canon, Doble Patada | Mar llamas | Ninguno |
| Silicobra | 30 | Giro Vil, Excavar, Deslumbrar | Mudar | Ninguno |

**Sexto combate** · Tiene lugar en la Ruta 7 . En este combate Paul tiene una hiperpoción que puede usar con cualquiera de sus Pokémon.

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Trevenant | 34 | Asta Drenaje, Garra Umbría, Rayo Confuso | Cura natural | Ninguno |
| Heatmor | 34 | Látigo Ígneo, Picadura, Cuchillada, Lengüetazo | Absorbe fuego | Ninguno |
| Snorlax | 35 | Golpe Cuerpo, Reserva, Cuerpo Pesado | Sebo | Ninguno |
| Boltund | 35 | Chispa, Triturar, Rugido, Moflete Estático | Mandíbula fuerte | Ninguno |
| Inteleon | 37 | Disparo Certero, Golpe Bajo, Ojos Llorosos, Remolino/Torbellino | Torrente | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Trevenant | 34 | Asta Drenaje, Garra Umbría, Rayo Confuso | Cura natural | Ninguno |
| Heatmor | 34 | Látigo Ígneo, Picadura, Cuchillada, Lengüetazo | Absorbe fuego | Ninguno |
| Snorlax | 35 | Golpe Cuerpo, Reserva, Cuerpo Pesado | Sebo | Ninguno |
| Boltund | 35 | Chispa, Triturar, Rugido, Moflete Estático | Mandíbula fuerte | Ninguno |
| Rillaboom | 37 | Batería Asalto, Desarme, Atizar, Giro Vil | Espesura | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Trevenant | 34 | Asta Drenaje, Garra Umbría, Rayo Confuso | Cura natural | Ninguno |
| Heatmor | 34 | Látigo Ígneo, Picadura, Cuchillada, Lengüetazo | Absorbe fuego | Ninguno |
| Snorlax | 35 | Golpe Cuerpo, Reserva, Cuerpo Pesado | Sebo | Ninguno |
| Boltund | 35 | Chispa, Triturar, Rugido, Moflete Estático | Mandíbula fuerte | Ninguno |
| Cinderace | 37 | Balón Ígneo, Golpe Cabeza, Acróbata, Agilidad | Mar llamas | Ninguno |

**Séptimo combate** · Tiene lugar en las termas de Pueblo Auriga .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 40 | Doble Patada, Derribo, Gruñido, Rizo Defensa | Impasible | Ninguno |
| Corviknight | 40 | Pico Taladro, Cara Susto, Picoteo, Ataque Furia | Nerviosismo | Ninguno |
| Pincurchin | 39 | Chispa, Rayo Burbuja, Maldición | Pararrayos | Ninguno |
| Snorlax | 39 | Cuerpo Pesado, Golpe Cuerpo, Triturar | Sebo | Ninguno |
| Inteleon | 41 | Disparo Certero, Ojos Llorosos, Hidroariete, Golpe Bajo | Torrente | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 40 | Doble Patada, Derribo, Gruñido, Rizo Defensa | Impasible | Ninguno |
| Corviknight | 40 | Pico Taladro, Cara Susto, Picoteo, Ataque Furia | Nerviosismo | Ninguno |
| Pincurchin | 39 | Chispa, Rayo Burbuja, Maldición | Pararrayos | Ninguno |
| Snorlax | 39 | Cuerpo Pesado, Golpe Cuerpo, Triturar | Sebo | Ninguno |
| Rillaboom | 41 | Batería Asalto, Doble Golpe, Demolición, Desarme | Espesura | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 40 | Doble Patada, Derribo, Gruñido, Rizo Defensa | Impasible | Ninguno |
| Corviknight | 40 | Pico Taladro, Cara Susto, Picoteo, Ataque Furia | Nerviosismo | Ninguno |
| Pincurchin | 39 | Chispa, Rayo Burbuja, Maldición | Pararrayos | Ninguno |
| Snorlax | 39 | Cuerpo Pesado, Golpe Cuerpo, Triturar | Sebo | Ninguno |
| Cinderace | 41 | Balón Ígneo, Contraataque, Megapatada, Doble Patada | Mar llamas | Ninguno |

**Octavo combate** · Tiene lugar en la Liga Pokémon . Su inicial será Dinamaxizado al entrar en combate.

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 48 | Rizo Algodón, Inversión, Golpe Cuerpo, Cabezazo Zen | Impasible | Ninguno |
| Corviknight | 48 | Ala de Acero, Pico Taladro, Cara Susto, Contoneo | Nerviosismo | Ninguno |
| Pincurchin | 47 | Rayo, Puya Nociva, Maldición | Pararrayos | Ninguno |
| Snorlax | 47 | Cuerpo Pesado, Fuerza Equina, Machada | Sebo | Ninguno |
| Inteleon | 49 | Disparo Certero, Disparo Lodo, Viento Hielo, Pulso Umbrío | Torrente | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 48 | Rizo Algodón, Inversión, Golpe Cuerpo, Cabezazo Zen | Impasible | Ninguno |
| Corviknight | 48 | Ala de Acero, Pico Taladro, Cara Susto, Contoneo | Nerviosismo | Ninguno |
| Pincurchin | 47 | Rayo, Puya Nociva, Maldición | Pararrayos | Ninguno |
| Snorlax | 47 | Cuerpo Pesado, Fuerza Equina, Machada | Sebo | Ninguno |
| Rillaboom | 49 | Batería Asalto, Alarido, Fuerza Equina, Alboroto | Espesura | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 48 | Rizo Algodón, Inversión, Golpe Cuerpo, Cabezazo Zen | Impasible | Ninguno |
| Corviknight | 48 | Ala de Acero, Pico Taladro, Cara Susto, Contoneo | Nerviosismo | Ninguno |
| Pincurchin | 47 | Rayo, Puya Nociva, Maldición | Pararrayos | Ninguno |
| Snorlax | 47 | Cuerpo Pesado, Fuerza Equina, Machada | Sebo | Ninguno |
| Cinderace | 49 | Balón Ígneo, Contraataque, Lanzamugre, Bote | Mar llamas | Ninguno |

**Noveno combate** · Tiene lugar en el Bosque Oniria después de que el jugador se convierta en campeón.

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 59 | Rizo Algodón, Doble Patada, Doble Filo, Golpe Cabeza | Impasible | Ninguno |
| Corviknight | 59 | Ala de Acero, Pico Taladro, Cara Susto, Pájaro Osado | Nerviosismo | Ninguno |
| Pincurchin | 58 | Electropunzada, Puya Nociva, Rayo Burbuja, Ataque Furia | Pararrayos | Ninguno |
| Snorlax | 58 | Machada, Fuerza Equina, Cuerpo Pesado, Triturar | Sebo | Ninguno |
| Cramorant | 58 | Buceo, Pico Taladro, Golpe Mordaza, Ala de Acero | Tragamisil | Ninguno |
| Inteleon | 60 | Disparo Certero, Golpe Bajo, Hidroariete, Ida y Vuelta | Torrente | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 59 | Rizo Algodón, Doble Patada, Doble Filo, Golpe Cabeza | Impasible | Ninguno |
| Corviknight | 59 | Ala de Acero, Pico Taladro, Cara Susto, Pájaro Osado | Nerviosismo | Ninguno |
| Pincurchin | 58 | Electropunzada, Puya Nociva, Rayo Burbuja, Ataque Furia | Pararrayos | Ninguno |
| Snorlax | 58 | Machada, Fuerza Equina, Cuerpo Pesado, Triturar | Sebo | Ninguno |
| Cramorant | 58 | Buceo, Pico Taladro, Golpe Mordaza, Ala de Acero | Tragamisil | Ninguno |
| Rillaboom | 60 | Batería Asalto, Atizar, Desarme, Alboroto | Espesura | Ninguno |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 59 | Rizo Algodón, Doble Patada, Doble Filo, Golpe Cabeza | Impasible | Ninguno |
| Corviknight | 59 | Ala de Acero, Pico Taladro, Cara Susto, Pájaro Osado | Nerviosismo | Ninguno |
| Pincurchin | 58 | Electropunzada, Puya Nociva, Rayo Burbuja, Ataque Furia | Pararrayos | Ninguno |
| Snorlax | 58 | Machada, Fuerza Equina, Cuerpo Pesado, Triturar | Sebo | Ninguno |
| Cramorant | 58 | Buceo, Pico Taladro, Golpe Mordaza, Ala de Acero | Tragamisil | Ninguno |
| Cinderace | 60 | Balón Ígneo, Golpe Cabeza, Doble Filo, Agilidad | Mar llamas | Ninguno |

**Décimo combate** · Tiene lugar en el Bosque Oniria después de capturar a Zacian o Zamazenta . En Pokémon Espada :

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 69 | Rizo Algodón, Doble Patada, Doble Filo, Golpe Cabeza | Impasible | Ninguno |
| Snorlax | 68 | Machada, Terremoto, Cuerpo Pesado, Triturar | Sebo | Ninguno |
| Pincurchin | 68 | Electropunzada, Puya Nociva, Hidroariete, Recuperación | Pararrayos | Ninguno |
| Corviknight | 69 | Ala de Acero, Pico Taladro, Contoneo, Pantalla de Luz | Nerviosismo | Ninguno |
| Inteleon | 70 | Disparo Certero, Golpe Bajo, Rayo Hielo, Pulso Umbrío | Torrente | Ninguno |
| Zamazenta | 70 | Triturar, Embate Supremo, Psicocolmillo, Carantoña | Escudo recio | Escudo oxidado |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 69 | Rizo Algodón, Doble Patada, Doble Filo, Golpe Cabeza | Impasible | Ninguno |
| Snorlax | 68 | Machada, Terremoto, Cuerpo Pesado, Triturar | Desconocida | Sebo |
| Pincurchin | 68 | Electropunzada, Puya Nociva, Hidroariete, Recuperación | Pararrayos | Ninguno |
| Corviknight | 69 | Ala de Acero, Pico Taladro, Contoneo, Pantalla de Luz | Nerviosismo | Ninguno |
| Rillaboom | 70 | Batería Asalto, Atizar, Desarme, Fuerza Equina | Espesura | Ninguno |
| Zamazenta | 70 | Triturar, Embate Supremo, Psicocolmillo, Carantoña | Escudo recio | Escudo oxidado |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 69 | Rizo Algodón, Doble Patada, Doble Filo, Golpe Cabeza | Impasible | Ninguno |
| Snorlax | 68 | Machada, Terremoto, Cuerpo Pesado, Triturar | Desconocida | Sebo |
| Pincurchin | 68 | Electropunzada, Puya Nociva, Hidroariete, Recuperación | Pararrayos | Ninguno |
| Corviknight | 69 | Ala de Acero, Pico Taladro, Contoneo, Pantalla de Luz | Nerviosismo | Ninguno |
| Cinderace | 70 | Balón Ígneo, Cabeza de Hierro, Lanzamugre, Cabezazo Zen | Mar llamas | Ninguno |
| Zamazenta | 70 | Triturar, Embate Supremo, Psicocolmillo, Carantoña | Escudo recio | Escudo oxidado |

**En** · Pokémon Escudo :

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 69 | Rizo Algodón, Doble Patada, Doble Filo, Golpe Cabeza | Impasible | Ninguno |
| Snorlax | 68 | Machada, Terremoto, Cuerpo Pesado, Triturar | Sebo | Ninguno |
| Pincurchin | 68 | Electropunzada, Puya Nociva, Hidroariete, Recuperación | Pararrayos | Ninguno |
| Corviknight | 69 | Ala de Acero, Pico Taladro, Contoneo, Pantalla de Luz | Nerviosismo | Ninguno |
| Inteleon | 70 | Disparo Certero, Golpe Bajo, Rayo Hielo, Pulso Umbrío | Torrente | Ninguno |
| Zacian | 70 | Triturar, Tajo Supremo, Voltio Cruel, A Bocajarro | Espada indómita | Espada oxidada |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 69 | Rizo Algodón, Doble Patada, Doble Filo, Golpe Cabeza | Impasible | Ninguno |
| Snorlax | 68 | Machada, Terremoto, Cuerpo Pesado, Triturar | Sebo | Ninguno |
| Pincurchin | 68 | Electropunzada, Puya Nociva, Hidroariete, Recuperación | Pararrayos | Ninguno |
| Corviknight | 69 | Ala de Acero, Pico Taladro, Contoneo, Pantalla de Luz | Nerviosismo | Ninguno |
| Rillaboom | 70 | Batería Asalto, Atizar, Desarme, Fuerza Equina | Espesura | Ninguno |
| Zacian | 70 | Triturar, Tajo Supremo, Voltio Cruel, A Bocajarro | Espada indómita | Espada oxidada |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 69 | Rizo Algodón, Doble Patada, Doble Filo, Golpe Cabeza | Impasible | Ninguno |
| Snorlax | 68 | Machada, Terremoto, Cuerpo Pesado, Triturar | Sebo | Ninguno |
| Pincurchin | 68 | Electropunzada, Puya Nociva, Hidroariete, Recuperación | Pararrayos | Ninguno |
| Corviknight | 69 | Ala de Acero, Pico Taladro, Contoneo, Pantalla de Luz | Nerviosismo | Ninguno |
| Cinderace | 70 | Balón Ígneo, Cabeza de Hierro, Lanzamugre, Cabezazo Zen | Mar llamas | Ninguno |
| Zacian | 70 | Triturar, Tajo Supremo, Voltio Cruel, A Bocajarro | Espada indómita | Espada oxidada |

**Torneos de liga** · Paul puede ser uno de los entrenadores a combatir en los torneos de liga del Estadio de Puntera . En Pokémon Espada :

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 69 | Rizo Algodón, Doble Patada, Doble Filo, Golpe Cabeza | Impasible | Ninguno |
| Snorlax | 68 | Machada, Terremoto, Cuerpo Pesado, Triturar | Desconocida | Sebo |
| Inteleon | 70 | Disparo Certero, Golpe Bajo, Rayo Hielo, Pulso Umbrío | Torrente | Ninguno |
| Corviknight Gigamax | 70 | Ala de Acero, Pico Taladro, Contoneo, Pantalla de Luz | Nerviosismo | Ninguno |
| Zamazenta | 70 | Triturar, Embate Supremo, Defensa Férrea, Carantoña | Escudo recio | Escudo oxidado |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 69 | Rizo Algodón, Doble Patada, Doble Filo, Golpe Cabeza | Impasible | Ninguno |
| Snorlax | 68 | Machada, Terremoto, Cuerpo Pesado, Triturar | Desconocida | Sebo |
| Rillaboom | 70 | Batería Asalto, Atizar, Desarme, Fuerza Equina | Espesura | Ninguno |
| Corviknight Gigamax | 70 | Ala de Acero, Pico Taladro, Contoneo, Pantalla de Luz | Nerviosismo | Ninguno |
| Zamazenta | 70 | Triturar, Embate Supremo, Defensa Férrea, Carantoña | Escudo recio | Escudo oxidado |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 69 | Rizo Algodón, Doble Patada, Doble Filo, Golpe Cabeza | Impasible | Ninguno |
| Snorlax | 68 | Machada, Terremoto, Cuerpo Pesado, Triturar | Desconocida | Sebo |
| Cinderace | 70 | Balón Ígneo, Cabeza de Hierro, Lanzamugre, Puntapié | Mar llamas | Ninguno |
| Corviknight Gigamax | 70 | Ala de Acero, Pico Taladro, Contoneo, Pantalla de Luz | Nerviosismo | Ninguno |
| Zamazenta | 70 | Triturar, Embate Supremo, Defensa Férrea, Carantoña | Escudo recio | Escudo oxidado |

**En** · Pokémon Escudo :

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 69 | Rizo Algodón, Doble Patada, Doble Filo, Golpe Cabeza | Impasible | Ninguno |
| Snorlax | 68 | Machada, Terremoto, Cuerpo Pesado, Triturar | Sebo | Ninguno |
| Inteleon | 70 | Disparo Certero, Golpe Bajo, Rayo Hielo, Pulso Umbrío | Torrente | Ninguno |
| Corviknight Gigamax | 70 | Ala de Acero, Pico Taladro, Contoneo, Pantalla de Luz | Nerviosismo | Ninguno |
| Zacian | 70 | Triturar, Tajo Supremo, Danza Espada, A Bocajarro | Espada indómita | Espada oxidada |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 69 | Rizo Algodón, Doble Patada, Doble Filo, Golpe Cabeza | Impasible | Ninguno |
| Snorlax | 68 | Machada, Terremoto, Cuerpo Pesado, Triturar | Sebo | Ninguno |
| Rillaboom | 70 | Batería Asalto, Atizar, Desarme, Fuerza Equina | Espesura | Ninguno |
| Corviknight Gigamax | 70 | Ala de Acero, Pico Taladro, Contoneo, Pantalla de Luz | Nerviosismo | Ninguno |
| Zacian | 70 | Triturar, Tajo Supremo, Danza Espada, A Bocajarro | Espada indómita | Espada oxidada |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 69 | Rizo Algodón, Doble Patada, Doble Filo, Golpe Cabeza | Impasible | Ninguno |
| Snorlax | 68 | Machada, Terremoto, Cuerpo Pesado, Triturar | Sebo | Ninguno |
| Cinderace | 70 | Balón Ígneo, Cabeza de Hierro, Lanzamugre, Puntapié | Mar llamas | Ninguno |
| Corviknight Gigamax | 70 | Ala de Acero, Pico Taladro, Contoneo, Pantalla de Luz | Nerviosismo | Ninguno |
| Zacian | 70 | Triturar, Tajo Supremo, Danza Espada, A Bocajarro | Espada indómita | Espada oxidada |

**Torneo** · Estrellas de Galar En Pokémon Espada :

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 69 | Rizo Algodón, Doble Patada, Doble Filo, Golpe Cabeza | Impasible | Ninguno |
| Inteleon Gigamax | 70 | Disparo Certero, Golpe Bajo, Rayo Hielo, Pulso Umbrío | Torrente | Ninguno |
| Zamazenta | 70 | Triturar, Embate Supremo, Psicocolmillo, Carantoña | Escudo recio | Escudo oxidado |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 69 | Rizo Algodón, Doble Patada, Doble Filo, Golpe Cabeza | Impasible | Ninguno |
| Rillaboom Gigamax | 70 | Batería Asalto, Atizar, Desarme, Fuerza Equina | Espesura | Ninguno |
| Zamazenta | 70 | Triturar, Embate Supremo, Psicocolmillo, Carantoña | Escudo recio | Escudo oxidado |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 69 | Rizo Algodón, Doble Patada, Doble Filo, Golpe Cabeza | Impasible | Ninguno |
| Cinderace Gigamax | 70 | Balón Ígneo, Cabeza de Hierro, Lanzamugre, Puntapié | Mar llamas | Ninguno |
| Zamazenta | 70 | Triturar, Embate Supremo, Psicocolmillo, Carantoña | Escudo recio | Escudo oxidado |

**En** · Pokémon Escudo :

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 69 | Rizo Algodón, Doble Patada, Doble Filo, Golpe Cabeza | Impasible | Ninguno |
| Inteleon Gigamax | 70 | Disparo Certero, Golpe Bajo, Rayo Hielo, Pulso Umbrío | Torrente | Ninguno |
| Zacian | 70 | Triturar, Tajo Supremo, Danza Espada, A Bocajarro | Espada indómita | Espada oxidada |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 69 | Rizo Algodón, Doble Patada, Doble Filo, Golpe Cabeza | Impasible | Ninguno |
| Rillaboom Gigamax | 70 | Batería Asalto, Atizar, Desarme, Fuerza Equina | Espesura | Ninguno |
| Zacian | 70 | Triturar, Tajo Supremo, Danza Espada, A Bocajarro | Espada indómita | Espada oxidada |

**Combate**

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Dubwool | 69 | Rizo Algodón, Doble Patada, Doble Filo, Golpe Cabeza | Impasible | Ninguno |
| Cinderace Gigamax | 70 | Balón Ígneo, Cabeza de Hierro, Lanzamugre, Puntapié | Mar llamas | Ninguno |
| Zacian | 70 | Triturar, Tajo Supremo, Danza Espada, A Bocajarro | Espada indómita | Espada oxidada |

### Roxy (Marnie) · Rival

**Primer combate** · Tiene lugar en el Hotel Budew , en Ciudad Pistón , tras haber conseguido la Medalla Planta y la Medalla Agua .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Croagunk | 24 | Picotazo Veneno, Desquite, Golpe Bajo, Carga Tóxica | Piel seca | Ninguno |
| Scraggy | 24 | Golpe Cabeza, Patada Baja, Paliza | Mudar | Ninguno |
| Morpeko | 26 | Mordisco, Impactrueno, Ataque Rápido | Mutapetito | Ninguno |

**Segundo combate** · Tiene lugar en la entrada de Pueblo Crampón .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Liepard | 42 | Maquinación, Golpe Bajo, Sorpresa, Tormento | Bromista | Ninguno |
| Toxicroak | 43 | Puya Nociva, Contoneo, Golpe Bajo, Carga Tóxica | Piel seca | Ninguno |
| Scrafty | 43 | Demolición, Contoneo, Cara Susto, Triturar | Mudar | Ninguno |
| Morpeko | 44 | Tormento, Mordisco, Ataque Rápido, Chispa | Mutapetito | Ninguno |

**Tercer combate** · Tiene lugar en el Estadio de Puntera en la durante el Torneo de Medallistas de la Copa de Campeones de la Liga Pokémon de Galar.

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Liepard | 47 | Sorpresa, Tormento, Maquinación, Alarido | Bromista | Ninguno |
| Toxicroak | 47 | Carga Tóxica, Golpe Bajo, Contoneo, Tóxico | Piel seca | Ninguno |
| Scrafty | 47 | Demolición, Cara Susto, Triturar, Contoneo | Mudar | Ninguno |
| Morpeko | 48 | Tormento, Chispa, Semilladora, Mordisco | Mutapetito | Ninguno |
| Grimmsnarl Gigamax | 49 | Choque Anímico, Corpulencia, Lariat Oscuro, Tormento | Bromista | Ninguno |

**Liepard ♀ Nv. 59/73** · Movimientos Sorpresa Maquinación Alarido Tormento Habilidad Bromista Objeto Ninguno Toxicroak ♀ Nv. 59/72 Movimientos Puño drenaje Puya nociva Lanzamugre Terremoto Habilidad Piel seca Objeto Ninguno Scrafty ♀ Nv. 59/72 Movimientos Puño dren

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Morpeko | 73 | Rueda Aural, Bomba Germen, Tormento, Ataque Rápido | Mutapetito | Ninguno |
| Scrafty | 72 | Puño Hielo, Puño Trueno, Puño Drenaje, Triturar | Desconocida | Ninguno |
| Grimmsnarl Gigamax | 74 | Choque Anímico, Lariat Oscuro, Corpulencia, Carantoña | Bromista | Ninguno |

### Berto (Bede) · Rival

**Primer combate** · Tiene lugar en la Mina de Galar .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Solosis | 13 | Confusión, Esfuerzo | Muro mágico | Ninguno |
| Gothita | 15 | Psicorrayo, Destructor, Cosquillas | Tenacidad | Ninguno |
| Hatenna | 16 | Confusión, Voz Cautivadora, Canon | Anticipación | Ninguno |

**Segundo combate** · Tiene lugar en la Mina de Galar n.° 2 .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Solosis | 21 | Psicocarga, Psicorrayo, Esfuerzo | Muro mágico | Ninguno |
| Gothita | 22 | Psicocarga, Tumba Rocas, Psicorrayo | Tenacidad | Ninguno |
| Ponyta de Galar | 22 | Confusión, Viento Feérico | Velo pastel | Ninguno |
| Hatenna | 23 | Psicorrayo, Voz Cautivadora | Anticipación | Ninguno |

**Tercer combate** · Tiene lugar en Pueblo Ladera .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Duosion | 32 | Pantalla de Luz, Reflejo, Psicocarga, Psicorrayo | Muro mágico | Ninguno |
| Gothorita | 32 | Llanto Falso, Psicorrayo, Tumba Rocas | Tenacidad | Ninguno |
| Ponyta de Galar | 33 | Viento Feérico, Psicorrayo, Agilidad | Velo pastel | Ninguno |
| Hattrem | 35 | Brillo Mágico, Psicorrayo | Anticipación | Ninguno |

**Cuarto combate** · Tiene lugar en la Liga Pokémon como líder de gimnasio. Hatterene tiene la capacidad de Gigamaxizarse .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Mawile | 51 | Carantoña, Cabeza de Hierro, Triturar | Intimidación | Ninguno |
| Gardevoir | 51 | Psíquico, Brillo Mágico, Paz Mental, Deseo | Sincronía | Ninguno |
| Rapidash de Galar | 52 | Psicocorte, Derribo, Brillo Mágico, Ataque Rápido | Velo pastel | Ninguno |
| Hatterene Gigamax | 53 | Psíquico, Brillo Mágico, Paz Mental, Llama Embrujada | Anticipación | Ninguno |

**Quinto combate** · Tras convertirte en campeón , al visitar el Estadio de Plié es posible enfrentarse a Berto.

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Mawile | 61 | Carantoña, Triturar, Cabeza de Hierro, Llanto Falso | Intimidación | Ninguno |
| Gardevoir | 61 | Brillo Mágico, Psíquico, Hoja Mágica, Premonición | Sincronía | Ninguno |
| Rapidash de Galar | 62 | Brillo Mágico, Pisotón, Psicocorte, Cuerno Certero | Velo pastel | Ninguno |
| Hatterene | 63 | Psíquico, Brillo Mágico, Llama Embrujada, Paz Mental | Anticipación | Ninguno |

**Sexto combate** · Berto es uno de los participantes en el torneo de campeones. Hatterene tiene la capacidad de Gigamaxizarse .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Mawile | 61 | Carantoña, Triturar, Cabeza de Hierro, Llanto Falso | Intimidación | Ninguno |
| Gardevoir | 61 | Brillo Mágico, Psíquico, Energibola, Bola Sombra | Sincronía | Ninguno |
| Rapidash de Galar | 62 | Brillo Mágico, Taladradora, Cabezazo Zen, Cuerno Certero | Velo pastel | Ninguno |
| Sylveon | 62 | Pantalla de Luz, Fuerza Lunar, Bola Sombra, Psicocarga | Gran encanto | Ninguno |
| Hatterene Gigamax | 63 | Psíquico, Brillo Mágico, Pulso Umbrío, Paz Mental | Anticipación | Ninguno |

**Torneo estrellas de** · Galar Berto es uno de los personajes que participan en el Torneo Estrellas de Galar , lo podras escoger como compañero teniendo 5 victorias o podría ser uno de tus contrincantes. Hatterene tiene la capacidad de Gigamaxizarse .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Mawile | 72 | Carantoña, Triturar, Cabeza de Hierro, Llanto Falso | Intimidación | Ninguno |
| Rapidash de Galar | 73 | Brillo Mágico, Taladradora, Cabezazo Zen, Cuerno Certero | Velo pastel | Ninguno |
| Hatterene Gigamax | 74 | Psíquico, Brillo Mágico, Pulso Umbrío, Paz Mental | Anticipación | Ninguno |

### Mary (Sonia) · Ayudante de la profesora

_Sin equipos en la página._

### Rose (Rose) · Presidente de la Liga

**Combate en la** · Planta Eléctrica Su Copperajah tiene la habilidad de gigamaxizarse .

| Pokémon | Nv. | Movimientos | Habilidad | Objeto |
|---|---|---|---|---|
| Escavalier | 55 | Cabeza de Hierro, Danza Espada, Taladradora, Megacuerno | Caparazón | Ninguno |
| Ferrothorn | 55 | Giro Bola, Maldición, Plancha Corporal, Latigazo | Punta acero | Ninguno |
| Perrserker | 55 | Cabeza de Hierro, Garra Umbría, Chirrido, Golpe Mordaza | Garra dura | Ninguno |
| Klinklang | 56 | Rueda Doble, Voltio Cruel, Buena Baza, Cambio de Marcha | Menos | Ninguno |
| Copperajah Gigamax | 57 | Cabeza de Hierro, Cuerpo Pesado, Fuerza Equina, Cabezazo Zen | Potencia bruta | Ninguno |

## 3. Pokédex de Galar (la del juego base)

Total = suma de estadísticas. Evoluciona: a qué y cómo. «Personal» es el índice de la entrada en `personal_total.bin` (las formas van a partir del 899).

| Galar | Nac. | Pokémon | Forma | Tipos | PS | At | Def | AtE | DefE | Vel | Total | Habilidades | Oculta | Captura | Evoluciona |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 810 | Grookey |  | Planta | 50 | 65 | 50 | 40 | 40 | 65 | 310 | Espesura | Herbogénesis | 45 | Thwackey (nivel 16) |
| 2 | 811 | Thwackey |  | Planta | 70 | 85 | 70 | 55 | 60 | 80 | 420 | Espesura | Herbogénesis | 45 | Rillaboom (nivel 35) |
| 3 | 812 | Rillaboom |  | Planta | 100 | 125 | 90 | 60 | 70 | 85 | 530 | Espesura | Herbogénesis | 45 |  |
| 4 | 813 | Scorbunny |  | Fuego | 50 | 71 | 40 | 40 | 40 | 69 | 310 | Mar Llamas | Líbero | 45 | Raboot (nivel 16) |
| 5 | 814 | Raboot |  | Fuego | 65 | 86 | 60 | 55 | 60 | 94 | 420 | Mar Llamas | Líbero | 45 | Cinderace (nivel 35) |
| 6 | 815 | Cinderace |  | Fuego | 80 | 116 | 75 | 65 | 75 | 119 | 530 | Mar Llamas | Líbero | 45 |  |
| 7 | 816 | Sobble |  | Agua | 50 | 40 | 40 | 70 | 40 | 70 | 310 | Torrente | Francotirador | 45 | Drizzile (nivel 16) |
| 8 | 817 | Drizzile |  | Agua | 65 | 60 | 55 | 95 | 55 | 90 | 420 | Torrente | Francotirador | 45 | Inteleon (nivel 35) |
| 9 | 818 | Inteleon |  | Agua | 70 | 85 | 65 | 125 | 65 | 120 | 530 | Torrente | Francotirador | 45 |  |
| 10 | 824 | Blipbug |  | Bicho | 25 | 20 | 20 | 25 | 45 | 45 | 180 | Enjambre / Ojo Compuesto | Telepatía | 255 | Dottler (nivel 10) |
| 11 | 825 | Dottler |  | Bicho/Psíquico | 50 | 35 | 80 | 50 | 90 | 30 | 335 | Enjambre / Ojo Compuesto | Telepatía | 120 | Orbeetle (nivel 30) |
| 12 | 826 | Orbeetle |  | Bicho/Psíquico | 60 | 45 | 110 | 80 | 120 | 90 | 505 | Enjambre / Cacheo | Telepatía | 45 |  |
| 13 | 10 | Caterpie |  | Bicho | 45 | 30 | 35 | 20 | 20 | 45 | 195 | Polvo Escudo | Fuga | 255 | Metapod (nivel 7) |
| 14 | 11 | Metapod |  | Bicho | 50 | 20 | 55 | 25 | 25 | 30 | 205 | Mudar | Mudar | 120 | Butterfree (nivel 10) |
| 15 | 12 | Butterfree |  | Bicho/Volador | 60 | 45 | 50 | 90 | 80 | 70 | 395 | Ojo Compuesto | Cromolente | 45 |  |
| 16 | 736 | Grubbin |  | Bicho | 47 | 62 | 45 | 55 | 45 | 46 | 300 | Enjambre | Enjambre | 255 | Charjabug (nivel 20) |
| 17 | 737 | Charjabug |  | Bicho/Eléctrico | 57 | 82 | 95 | 55 | 75 | 36 | 400 | Batería | Batería | 120 | Vikavolt (objeto: Piedra Trueno) |
| 18 | 738 | Vikavolt |  | Bicho/Eléctrico | 77 | 70 | 90 | 145 | 75 | 43 | 500 | Levitación | Levitación | 45 |  |
| 19 | 163 | Hoothoot |  | Normal/Volador | 60 | 30 | 30 | 36 | 56 | 50 | 262 | Insomnio / Vista Lince | Cromolente | 255 | Noctowl (nivel 20) |
| 20 | 164 | Noctowl |  | Normal/Volador | 100 | 50 | 50 | 86 | 96 | 70 | 452 | Insomnio / Vista Lince | Cromolente | 90 |  |
| 21 | 821 | Rookidee |  | Volador | 38 | 47 | 35 | 33 | 35 | 57 | 245 | Vista Lince / Nerviosismo | Sacapecho | 255 | Corvisquire (nivel 18) |
| 22 | 822 | Corvisquire |  | Volador | 68 | 67 | 55 | 43 | 55 | 77 | 365 | Vista Lince / Nerviosismo | Sacapecho | 120 | Corviknight (nivel 38) |
| 23 | 823 | Corviknight |  | Volador/Acero | 98 | 87 | 105 | 53 | 85 | 67 | 495 | Presión / Nerviosismo | Coraza Reflejo | 45 |  |
| 24 | 819 | Skwovet |  | Normal | 70 | 55 | 55 | 35 | 35 | 25 | 275 | Carrillo | Gula | 255 | Greedent (nivel 24) |
| 25 | 820 | Greedent |  | Normal | 120 | 95 | 95 | 55 | 75 | 20 | 460 | Carrillo | Gula | 90 |  |
| 26 | 519 | Pidove |  | Normal/Volador | 50 | 55 | 50 | 36 | 30 | 43 | 264 | Sacapecho / Afortunado | Rivalidad | 255 | Tranquill (nivel 21) |
| 27 | 520 | Tranquill |  | Normal/Volador | 62 | 77 | 62 | 50 | 42 | 65 | 358 | Sacapecho / Afortunado | Rivalidad | 120 | Unfezant (nivel 32) |
| 28 | 521 | Unfezant |  | Normal/Volador | 80 | 115 | 80 | 65 | 55 | 93 | 488 | Sacapecho / Afortunado | Rivalidad | 45 |  |
| 29 | 827 | Nickit |  | Siniestro | 40 | 28 | 28 | 47 | 52 | 50 | 245 | Fuga / Liviano | Vigilante | 255 | Thievul (nivel 18) |
| 30 | 828 | Thievul |  | Siniestro | 70 | 58 | 58 | 87 | 92 | 90 | 455 | Fuga / Liviano | Vigilante | 127 |  |
| 31 | 263 | Zigzagoon |  | Normal | 38 | 30 | 41 | 30 | 41 | 60 | 240 | Recogida / Gula | Pies Rápidos | 255 | Linoone (nivel 20) |
| 31 | 263 | Zigzagoon | 1 | Siniestro/Normal | 38 | 30 | 41 | 30 | 41 | 60 | 240 | Recogida / Gula | Pies Rápidos | 255 | Linoone (forma 1) (nivel 20) |
| 32 | 264 | Linoone |  | Normal | 78 | 70 | 61 | 50 | 61 | 100 | 420 | Recogida / Gula | Pies Rápidos | 90 |  |
| 32 | 264 | Linoone | 1 | Siniestro/Normal | 78 | 70 | 61 | 50 | 61 | 100 | 420 | Recogida / Gula | Pies Rápidos | 90 | Obstagoon (nivel de noche 35) |
| 33 | 862 | Obstagoon |  | Siniestro/Normal | 93 | 90 | 101 | 60 | 81 | 95 | 520 | Audaz / Agallas | Competitivo | 45 |  |
| 34 | 831 | Wooloo |  | Normal | 42 | 40 | 55 | 40 | 45 | 48 | 270 | Peluche / Fuga | Antibalas | 255 | Dubwool (nivel 24) |
| 35 | 832 | Dubwool |  | Normal | 72 | 80 | 100 | 60 | 90 | 88 | 490 | Peluche / Impasible | Antibalas | 127 |  |
| 36 | 270 | Lotad |  | Agua/Planta | 40 | 30 | 30 | 40 | 50 | 30 | 220 | Nado Rápido / Cura Lluvia | Ritmo Propio | 255 | Lombre (nivel 14) |
| 37 | 271 | Lombre |  | Agua/Planta | 60 | 50 | 50 | 60 | 70 | 50 | 340 | Nado Rápido / Cura Lluvia | Ritmo Propio | 120 | Ludicolo (objeto: Piedra Agua) |
| 38 | 272 | Ludicolo |  | Agua/Planta | 80 | 70 | 70 | 90 | 100 | 70 | 480 | Nado Rápido / Cura Lluvia | Ritmo Propio | 45 |  |
| 39 | 273 | Seedot |  | Planta | 40 | 40 | 50 | 30 | 30 | 30 | 220 | Clorofila / Madrugar | Hurto | 255 | Nuzleaf (nivel 14) |
| 40 | 274 | Nuzleaf |  | Planta/Siniestro | 70 | 70 | 40 | 60 | 40 | 60 | 340 | Clorofila / Madrugar | Hurto | 120 | Shiftry (objeto: Piedra Hoja) |
| 41 | 275 | Shiftry |  | Planta/Siniestro | 90 | 100 | 60 | 90 | 60 | 80 | 480 | Clorofila / Madrugar | Hurto | 45 |  |
| 42 | 833 | Chewtle |  | Agua | 50 | 64 | 50 | 38 | 38 | 44 | 284 | Mandíbula Fuerte / Caparazón | Nado Rápido | 255 | Drednaw (nivel 22) |
| 43 | 834 | Drednaw |  | Agua/Roca | 90 | 115 | 90 | 48 | 68 | 74 | 485 | Mandíbula Fuerte / Caparazón | Nado Rápido | 75 |  |
| 44 | 509 | Purrloin |  | Siniestro | 41 | 50 | 37 | 50 | 37 | 66 | 281 | Flexibilidad / Liviano | Bromista | 255 | Liepard (nivel 20) |
| 45 | 510 | Liepard |  | Siniestro | 64 | 88 | 50 | 88 | 50 | 106 | 446 | Flexibilidad / Liviano | Bromista | 90 |  |
| 46 | 835 | Yamper |  | Eléctrico | 59 | 45 | 50 | 40 | 50 | 26 | 270 | Recogebolas | Cobardía | 255 | Boltund (nivel 25) |
| 47 | 836 | Boltund |  | Eléctrico | 69 | 90 | 60 | 90 | 60 | 121 | 490 | Mandíbula Fuerte | Tenacidad | 45 |  |
| 48 | 659 | Bunnelby |  | Normal | 38 | 36 | 38 | 32 | 36 | 57 | 237 | Recogida / Carrillo | Potencia | 255 | Diggersby (nivel 20) |
| 49 | 660 | Diggersby |  | Normal/Tierra | 85 | 56 | 77 | 50 | 77 | 78 | 423 | Recogida / Carrillo | Potencia | 127 |  |
| 50 | 572 | Minccino |  | Normal | 55 | 50 | 40 | 40 | 40 | 75 | 300 | Gran Encanto / Experto | Encadenado | 255 | Cinccino (objeto: Piedra Día) |
| 51 | 573 | Cinccino |  | Normal | 75 | 95 | 60 | 65 | 60 | 115 | 470 | Gran Encanto / Experto | Encadenado | 60 |  |
| 52 | 761 | Bounsweet |  | Planta | 42 | 30 | 38 | 30 | 38 | 32 | 210 | Defensa Hoja / Despiste | Velo Dulce | 235 | Steenee (nivel 18) |
| 53 | 762 | Steenee |  | Planta | 52 | 40 | 48 | 40 | 48 | 62 | 290 | Defensa Hoja / Despiste | Velo Dulce | 120 | Tsareena (nivel sabiendo el movimiento: Pisotón) |
| 54 | 763 | Tsareena |  | Planta | 72 | 120 | 98 | 50 | 98 | 72 | 510 | Defensa Hoja / Regia Presencia | Velo Dulce | 45 |  |
| 55 | 43 | Oddish |  | Planta/Veneno | 45 | 50 | 55 | 75 | 65 | 30 | 320 | Clorofila | Fuga | 255 | Gloom (nivel 21) |
| 56 | 44 | Gloom |  | Planta/Veneno | 60 | 65 | 70 | 85 | 75 | 40 | 395 | Clorofila | Hedor | 120 | Vileplume (objeto: Piedra Hoja); Bellossom (objeto: Piedra Solar) |
| 57 | 45 | Vileplume |  | Planta/Veneno | 75 | 80 | 85 | 110 | 90 | 50 | 490 | Clorofila | Efecto Espora | 45 |  |
| 58 | 182 | Bellossom |  | Planta | 75 | 80 | 95 | 90 | 100 | 50 | 490 | Clorofila | Alma Cura | 45 |  |
| 59 | 406 | Budew |  | Planta/Veneno | 40 | 30 | 35 | 50 | 70 | 55 | 280 | Cura Natural / Punto Tóxico | Defensa Hoja | 255 | Roselia (amistad de día) |
| 60 | 315 | Roselia |  | Planta/Veneno | 50 | 60 | 45 | 100 | 80 | 65 | 400 | Cura Natural / Punto Tóxico | Defensa Hoja | 150 | Roserade (objeto: Piedra Día) |
| 61 | 407 | Roserade |  | Planta/Veneno | 60 | 70 | 65 | 125 | 105 | 90 | 515 | Cura Natural / Punto Tóxico | Experto | 75 |  |
| 62 | 278 | Wingull |  | Agua/Volador | 40 | 30 | 30 | 55 | 30 | 85 | 270 | Vista Lince / Hidratación | Cura Lluvia | 190 | Pelipper (nivel 25) |
| 63 | 279 | Pelipper |  | Agua/Volador | 60 | 50 | 100 | 95 | 70 | 65 | 440 | Vista Lince / Llovizna | Cura Lluvia | 45 |  |
| 64 | 595 | Joltik |  | Bicho/Eléctrico | 50 | 47 | 50 | 57 | 50 | 65 | 319 | Ojo Compuesto / Nerviosismo | Enjambre | 190 | Galvantula (nivel 36) |
| 65 | 596 | Galvantula |  | Bicho/Eléctrico | 70 | 77 | 60 | 97 | 60 | 108 | 472 | Ojo Compuesto / Nerviosismo | Enjambre | 75 |  |
| 66 | 309 | Electrike |  | Eléctrico | 40 | 45 | 40 | 65 | 40 | 65 | 295 | Elec. Estática / Pararrayos | Menos | 120 | Manectric (nivel 26) |
| 67 | 310 | Manectric |  | Eléctrico | 70 | 75 | 60 | 105 | 60 | 105 | 475 | Elec. Estática / Pararrayos | Menos | 45 |  |
| 68 | 37 | Vulpix |  | Fuego | 38 | 41 | 40 | 50 | 65 | 65 | 299 | Absorbe Fuego | Sequía | 190 | Ninetales (objeto: Piedra Fuego) |
| 68 | 37 | Vulpix | 1 | Hielo | 38 | 41 | 40 | 50 | 65 | 65 | 299 | Manto Níveo | Nevada | 190 | Ninetales (forma 1) (objeto: Piedra Hielo) |
| 69 | 38 | Ninetales |  | Fuego | 73 | 76 | 75 | 81 | 100 | 100 | 505 | Absorbe Fuego | Sequía | 75 |  |
| 69 | 38 | Ninetales | 1 | Hielo/Hada | 73 | 67 | 75 | 81 | 100 | 109 | 505 | Manto Níveo | Nevada | 75 |  |
| 70 | 58 | Growlithe |  | Fuego | 55 | 70 | 45 | 70 | 50 | 60 | 350 | Intimidación / Absorbe Fuego | Justiciero | 190 | Arcanine (objeto: Piedra Fuego) |
| 71 | 59 | Arcanine |  | Fuego | 90 | 110 | 80 | 100 | 80 | 95 | 555 | Intimidación / Absorbe Fuego | Justiciero | 75 |  |
| 72 | 582 | Vanillite |  | Hielo | 36 | 50 | 50 | 65 | 60 | 44 | 305 | Gélido / Manto Níveo | Armadura Frágil | 255 | Vanillish (nivel 35) |
| 73 | 583 | Vanillish |  | Hielo | 51 | 65 | 65 | 80 | 75 | 59 | 395 | Gélido / Manto Níveo | Armadura Frágil | 120 | Vanilluxe (nivel 47) |
| 74 | 584 | Vanilluxe |  | Hielo | 71 | 95 | 85 | 110 | 95 | 79 | 535 | Gélido / Nevada | Armadura Frágil | 45 |  |
| 75 | 220 | Swinub |  | Hielo/Tierra | 50 | 50 | 40 | 30 | 30 | 50 | 250 | Despiste / Manto Níveo | Sebo | 225 | Piloswine (nivel 33) |
| 76 | 221 | Piloswine |  | Hielo/Tierra | 100 | 100 | 80 | 60 | 60 | 50 | 450 | Despiste / Manto Níveo | Sebo | 75 | Mamoswine (nivel sabiendo el movimiento: Poder Pasado) |
| 77 | 473 | Mamoswine |  | Hielo/Tierra | 110 | 130 | 80 | 70 | 60 | 80 | 530 | Despiste / Manto Níveo | Sebo | 50 |  |
| 78 | 225 | Delibird |  | Hielo/Volador | 45 | 55 | 45 | 65 | 45 | 75 | 330 | Espíritu Vital / Entusiasmo | Insomnio | 45 |  |
| 79 | 361 | Snorunt |  | Hielo | 50 | 50 | 50 | 50 | 50 | 50 | 300 | Fuerza Mental / Gélido | Veleta | 190 | Glalie (nivel 42); Froslass (objeto (hembra): Piedra Alba) |
| 80 | 362 | Glalie |  | Hielo | 80 | 80 | 80 | 80 | 80 | 80 | 480 | Fuerza Mental / Gélido | Veleta | 75 |  |
| 81 | 478 | Froslass |  | Hielo/Fantasma | 70 | 80 | 70 | 80 | 70 | 110 | 480 | Manto Níveo | Cuerpo Maldito | 75 |  |
| 82 | 343 | Baltoy |  | Tierra/Psíquico | 40 | 40 | 55 | 40 | 70 | 55 | 300 | Levitación | Levitación | 255 | Claydol (nivel 36) |
| 83 | 344 | Claydol |  | Tierra/Psíquico | 60 | 70 | 105 | 70 | 120 | 75 | 500 | Levitación | Levitación | 90 |  |
| 84 | 749 | Mudbray |  | Tierra | 70 | 100 | 70 | 45 | 55 | 45 | 385 | Ritmo Propio / Firmeza | Fuerza Mental | 190 | Mudsdale (nivel 30) |
| 85 | 750 | Mudsdale |  | Tierra | 100 | 125 | 100 | 55 | 85 | 35 | 500 | Ritmo Propio / Firmeza | Fuerza Mental | 60 |  |
| 86 | 557 | Dwebble |  | Bicho/Roca | 50 | 65 | 85 | 35 | 35 | 55 | 325 | Robustez / Caparazón | Armadura Frágil | 190 | Crustle (nivel 34) |
| 87 | 558 | Crustle |  | Bicho/Roca | 70 | 105 | 125 | 65 | 75 | 45 | 485 | Robustez / Caparazón | Armadura Frágil | 75 |  |
| 88 | 622 | Golett |  | Tierra/Fantasma | 59 | 74 | 50 | 35 | 50 | 35 | 303 | Puño Férreo / Zoquete | Indefenso | 190 | Golurk (nivel 43) |
| 89 | 623 | Golurk |  | Tierra/Fantasma | 89 | 124 | 80 | 55 | 80 | 55 | 483 | Puño Férreo / Zoquete | Indefenso | 90 |  |
| 90 | 517 | Munna |  | Psíquico | 76 | 25 | 45 | 67 | 55 | 24 | 292 | Alerta / Sincronía | Telepatía | 190 | Musharna (objeto: Piedra Lunar) |
| 91 | 518 | Musharna |  | Psíquico | 116 | 55 | 85 | 107 | 95 | 29 | 487 | Alerta / Sincronía | Telepatía | 75 |  |
| 92 | 177 | Natu |  | Psíquico/Volador | 40 | 50 | 45 | 70 | 45 | 70 | 320 | Sincronía / Madrugar | Espejo Mágico | 190 | Xatu (nivel 25) |
| 93 | 178 | Xatu |  | Psíquico/Volador | 65 | 75 | 70 | 95 | 70 | 95 | 470 | Sincronía / Madrugar | Espejo Mágico | 75 |  |
| 94 | 759 | Stufful |  | Normal/Lucha | 70 | 75 | 50 | 45 | 50 | 50 | 340 | Peluche / Zoquete | Gran Encanto | 140 | Bewear (nivel 27) |
| 95 | 760 | Bewear |  | Normal/Lucha | 120 | 125 | 80 | 55 | 60 | 60 | 500 | Peluche / Zoquete | Nerviosismo | 70 |  |
| 96 | 459 | Snover |  | Planta/Hielo | 60 | 62 | 50 | 62 | 60 | 40 | 334 | Nevada | Insonorizar | 120 | Abomasnow (nivel 40) |
| 97 | 460 | Abomasnow |  | Planta/Hielo | 90 | 92 | 75 | 92 | 85 | 60 | 494 | Nevada | Insonorizar | 60 |  |
| 98 | 98 | Krabby |  | Agua | 30 | 105 | 90 | 25 | 25 | 50 | 325 | Corte Fuerte / Caparazón | Potencia Bruta | 225 | Kingler (nivel 28) |
| 99 | 99 | Kingler |  | Agua | 55 | 130 | 115 | 50 | 50 | 75 | 475 | Corte Fuerte / Caparazón | Potencia Bruta | 60 |  |
| 100 | 194 | Wooper |  | Agua/Tierra | 55 | 45 | 45 | 25 | 25 | 15 | 210 | Humedad / Absorbe Agua | Ignorante | 255 | Quagsire (nivel 20) |
| 101 | 195 | Quagsire |  | Agua/Tierra | 95 | 85 | 85 | 65 | 65 | 35 | 430 | Humedad / Absorbe Agua | Ignorante | 90 |  |
| 102 | 341 | Corphish |  | Agua | 43 | 80 | 65 | 50 | 35 | 35 | 308 | Corte Fuerte / Caparazón | Adaptable | 205 | Crawdaunt (nivel 30) |
| 103 | 342 | Crawdaunt |  | Agua/Siniestro | 63 | 120 | 85 | 90 | 55 | 55 | 468 | Corte Fuerte / Caparazón | Adaptable | 155 |  |
| 104 | 290 | Nincada |  | Bicho/Tierra | 31 | 45 | 90 | 30 | 30 | 40 | 266 | Ojo Compuesto | Fuga | 255 | Ninjask (nivel (Ninjask) 20); Shedinja (nivel (Shedinja) 20) |
| 105 | 291 | Ninjask |  | Bicho/Volador | 61 | 90 | 45 | 50 | 50 | 160 | 456 | Impulso | Allanamiento | 120 |  |
| 106 | 292 | Shedinja |  | Bicho/Fantasma | 1 | 90 | 45 | 30 | 30 | 40 | 236 | Superguarda | Superguarda | 45 |  |
| 107 | 236 | Tyrogue |  | Lucha | 35 | 35 | 35 | 35 | 35 | 35 | 210 | Agallas / Impasible | Espíritu Vital | 75 | Hitmonchan (nivel (Defensa > Ataque) 20); Hitmonlee (nivel (Ataque > Defensa) 20); Hitmontop (nivel (Ataque = Defensa) 20) |
| 108 | 106 | Hitmonlee |  | Lucha | 50 | 120 | 53 | 35 | 110 | 87 | 455 | Flexibilidad / Audaz | Liviano | 45 |  |
| 109 | 107 | Hitmonchan |  | Lucha | 50 | 105 | 79 | 35 | 110 | 76 | 455 | Vista Lince / Puño Férreo | Fuerza Mental | 45 |  |
| 110 | 237 | Hitmontop |  | Lucha | 50 | 95 | 95 | 35 | 110 | 70 | 455 | Intimidación / Experto | Impasible | 45 |  |
| 111 | 674 | Pancham |  | Lucha | 67 | 82 | 62 | 46 | 48 | 43 | 348 | Puño Férreo / Rompemoldes | Intrépido | 220 | Pangoro (nivel con un tipo en el equipo: Normal 32) |
| 112 | 675 | Pangoro |  | Lucha/Siniestro | 95 | 124 | 78 | 69 | 71 | 58 | 495 | Puño Férreo / Rompemoldes | Intrépido | 65 |  |
| 113 | 599 | Klink |  | Acero | 40 | 55 | 70 | 45 | 60 | 30 | 300 | Más / Menos | Cuerpo Puro | 130 | Klang (nivel 38) |
| 114 | 600 | Klang |  | Acero | 60 | 80 | 95 | 70 | 85 | 50 | 440 | Más / Menos | Cuerpo Puro | 60 | Klinklang (nivel 49) |
| 115 | 601 | Klinklang |  | Acero | 60 | 100 | 115 | 70 | 85 | 90 | 520 | Más / Menos | Cuerpo Puro | 30 |  |
| 116 | 415 | Combee |  | Bicho/Volador | 30 | 30 | 42 | 30 | 42 | 70 | 244 | Recogemiel | Entusiasmo | 120 | Vespiquen (nivel (hembra) 21) |
| 117 | 416 | Vespiquen |  | Bicho/Volador | 70 | 80 | 102 | 80 | 102 | 40 | 474 | Presión | Nerviosismo | 45 |  |
| 118 | 436 | Bronzor |  | Acero/Psíquico | 57 | 24 | 86 | 24 | 86 | 23 | 300 | Levitación / Ignífugo | Metal Pesado | 255 | Bronzong (nivel 33) |
| 119 | 437 | Bronzong |  | Acero/Psíquico | 67 | 89 | 116 | 79 | 116 | 33 | 500 | Levitación / Ignífugo | Metal Pesado | 90 |  |
| 120 | 280 | Ralts |  | Psíquico/Hada | 28 | 25 | 25 | 45 | 35 | 40 | 198 | Sincronía / Calco | Telepatía | 235 | Kirlia (nivel 20) |
| 121 | 281 | Kirlia |  | Psíquico/Hada | 38 | 35 | 35 | 65 | 55 | 50 | 278 | Sincronía / Calco | Telepatía | 120 | Gardevoir (nivel 30); Gallade (objeto (macho): Piedra Alba) |
| 122 | 282 | Gardevoir |  | Psíquico/Hada | 68 | 65 | 65 | 125 | 115 | 80 | 518 | Sincronía / Calco | Telepatía | 45 |  |
| 123 | 475 | Gallade |  | Psíquico/Lucha | 68 | 125 | 65 | 65 | 115 | 80 | 518 | Impasible | Justiciero | 45 |  |
| 124 | 425 | Drifloon |  | Fantasma/Volador | 90 | 50 | 34 | 60 | 44 | 70 | 348 | Detonación / Liviano | Ímpetu Ardiente | 125 | Drifblim (nivel 28) |
| 125 | 426 | Drifblim |  | Fantasma/Volador | 150 | 80 | 44 | 90 | 54 | 80 | 498 | Detonación / Liviano | Ímpetu Ardiente | 60 |  |
| 126 | 829 | Gossifleur |  | Planta | 40 | 40 | 60 | 40 | 60 | 10 | 250 | Pelusa / Regeneración | Efecto Espora | 190 | Eldegoss (nivel 20) |
| 127 | 830 | Eldegoss |  | Planta | 60 | 50 | 90 | 80 | 120 | 60 | 460 | Pelusa / Regeneración | Efecto Espora | 75 |  |
| 128 | 420 | Cherubi |  | Planta | 45 | 35 | 45 | 62 | 53 | 35 | 275 | Clorofila | Clorofila | 190 | Cherrim (nivel 25) |
| 129 | 421 | Cherrim |  | Planta | 70 | 60 | 70 | 87 | 78 | 85 | 450 | Don Floral | Don Floral | 75 |  |
| 130 | 434 | Stunky |  | Veneno/Siniestro | 63 | 63 | 47 | 41 | 41 | 74 | 329 | Hedor / Detonación | Vista Lince | 225 | Skuntank (nivel 34) |
| 131 | 435 | Skuntank |  | Veneno/Siniestro | 103 | 93 | 67 | 71 | 61 | 84 | 479 | Hedor / Detonación | Vista Lince | 60 |  |
| 132 | 535 | Tympole |  | Agua | 50 | 50 | 40 | 50 | 40 | 64 | 294 | Nado Rápido / Hidratación | Absorbe Agua | 255 | Palpitoad (nivel 25) |
| 133 | 536 | Palpitoad |  | Agua/Tierra | 75 | 65 | 55 | 65 | 55 | 69 | 384 | Nado Rápido / Hidratación | Absorbe Agua | 120 | Seismitoad (nivel 36) |
| 134 | 537 | Seismitoad |  | Agua/Tierra | 105 | 95 | 75 | 85 | 75 | 74 | 509 | Nado Rápido / Toque Tóxico | Absorbe Agua | 45 |  |
| 135 | 355 | Duskull |  | Fantasma | 20 | 40 | 90 | 30 | 90 | 25 | 295 | Levitación | Cacheo | 190 | Dusclops (nivel 37) |
| 136 | 356 | Dusclops |  | Fantasma | 40 | 70 | 130 | 60 | 130 | 25 | 455 | Presión | Cacheo | 90 | Dusknoir (intercambio con objeto: Tela Terrible) |
| 137 | 477 | Dusknoir |  | Fantasma | 45 | 100 | 135 | 65 | 135 | 45 | 525 | Presión | Cacheo | 45 |  |
| 138 | 66 | Machop |  | Lucha | 70 | 80 | 50 | 35 | 35 | 35 | 305 | Agallas / Indefenso | Impasible | 180 | Machoke (nivel 28) |
| 139 | 67 | Machoke |  | Lucha | 80 | 100 | 70 | 50 | 60 | 45 | 405 | Agallas / Indefenso | Impasible | 90 | Machamp (intercambio) |
| 140 | 68 | Machamp |  | Lucha | 90 | 130 | 80 | 65 | 85 | 55 | 505 | Agallas / Indefenso | Impasible | 45 |  |
| 141 | 92 | Gastly |  | Fantasma/Veneno | 30 | 35 | 30 | 100 | 35 | 80 | 310 | Levitación | Levitación | 190 | Haunter (nivel 25) |
| 142 | 93 | Haunter |  | Fantasma/Veneno | 45 | 50 | 45 | 115 | 55 | 95 | 405 | Levitación | Levitación | 90 | Gengar (intercambio) |
| 143 | 94 | Gengar |  | Fantasma/Veneno | 60 | 65 | 60 | 130 | 75 | 110 | 500 | Cuerpo Maldito | Cuerpo Maldito | 45 |  |
| 144 | 129 | Magikarp |  | Agua | 20 | 10 | 55 | 15 | 20 | 80 | 200 | Nado Rápido | Cobardía | 255 | Gyarados (nivel 20) |
| 145 | 130 | Gyarados |  | Agua/Volador | 95 | 125 | 79 | 60 | 100 | 81 | 540 | Intimidación | Autoestima | 45 |  |
| 146 | 118 | Goldeen |  | Agua | 45 | 67 | 60 | 35 | 50 | 63 | 320 | Nado Rápido / Velo Agua | Pararrayos | 225 | Seaking (nivel 33) |
| 147 | 119 | Seaking |  | Agua | 80 | 92 | 65 | 65 | 80 | 68 | 450 | Nado Rápido / Velo Agua | Pararrayos | 60 |  |
| 148 | 223 | Remoraid |  | Agua | 35 | 65 | 35 | 65 | 35 | 65 | 300 | Entusiasmo / Francotirador | Veleta | 190 | Octillery (nivel 25) |
| 149 | 224 | Octillery |  | Agua | 75 | 105 | 75 | 105 | 75 | 45 | 480 | Ventosas / Francotirador | Veleta | 75 |  |
| 150 | 90 | Shellder |  | Agua | 30 | 65 | 100 | 45 | 25 | 40 | 305 | Caparazón / Encadenado | Funda | 190 | Cloyster (objeto: Piedra Agua) |
| 151 | 91 | Cloyster |  | Agua/Hielo | 50 | 95 | 180 | 85 | 45 | 70 | 525 | Caparazón / Encadenado | Funda | 60 |  |
| 152 | 349 | Feebas |  | Agua | 20 | 15 | 20 | 10 | 55 | 80 | 200 | Nado Rápido / Despiste | Adaptable | 255 | Milotic (intercambio con objeto: Escama Bella); Milotic (belleza) |
| 153 | 350 | Milotic |  | Agua | 95 | 60 | 79 | 100 | 125 | 81 | 540 | Escama Especial / Tenacidad | Gran Encanto | 60 |  |
| 154 | 550 | Basculin |  | Agua | 70 | 92 | 65 | 80 | 55 | 98 | 460 | Audaz / Adaptable | Rompemoldes | 25 |  |
| 155 | 746 | Wishiwashi |  | Agua | 45 | 20 | 20 | 25 | 25 | 40 | 175 | Banco | Banco | 60 |  |
| 156 | 771 | Pyukumuku |  | Agua | 55 | 60 | 130 | 30 | 130 | 5 | 410 | Revés | Ignorante | 60 |  |
| 157 | 568 | Trubbish |  | Veneno | 50 | 50 | 62 | 40 | 62 | 65 | 329 | Hedor / Viscosidad | Detonación | 190 | Garbodor (nivel 36) |
| 158 | 569 | Garbodor |  | Veneno | 80 | 95 | 82 | 60 | 82 | 75 | 474 | Hedor / Armadura Frágil | Detonación | 60 |  |
| 159 | 850 | Sizzlipede |  | Fuego/Bicho | 50 | 65 | 45 | 50 | 50 | 45 | 305 | Absorbe Fuego / Humo Blanco | Cuerpo Llama | 190 | Centiskorch (nivel 28) |
| 160 | 851 | Centiskorch |  | Fuego/Bicho | 100 | 115 | 65 | 90 | 90 | 65 | 525 | Absorbe Fuego / Humo Blanco | Cuerpo Llama | 75 |  |
| 161 | 837 | Rolycoly |  | Roca | 30 | 40 | 50 | 40 | 50 | 30 | 240 | Combustible / Ignífugo | Absorbe Fuego | 255 | Carkol (nivel 18) |
| 162 | 838 | Carkol |  | Roca/Fuego | 80 | 60 | 90 | 60 | 70 | 50 | 410 | Combustible / Cuerpo Llama | Absorbe Fuego | 120 | Coalossal (nivel 34) |
| 163 | 839 | Coalossal |  | Roca/Fuego | 110 | 80 | 120 | 80 | 90 | 30 | 510 | Combustible / Cuerpo Llama | Absorbe Fuego | 45 |  |
| 164 | 50 | Diglett |  | Tierra | 10 | 55 | 25 | 35 | 45 | 95 | 265 | Velo Arena / Trampa Arena | Poder Arena | 255 | Dugtrio (nivel 26) |
| 164 | 50 | Diglett | 1 | Tierra/Acero | 10 | 55 | 30 | 35 | 45 | 90 | 265 | Velo Arena / Rizos Rebeldes | Poder Arena | 255 | Dugtrio (forma 1) (nivel 26) |
| 165 | 51 | Dugtrio |  | Tierra | 35 | 100 | 50 | 50 | 70 | 120 | 425 | Velo Arena / Trampa Arena | Poder Arena | 50 |  |
| 165 | 51 | Dugtrio | 1 | Tierra/Acero | 35 | 100 | 60 | 50 | 70 | 110 | 425 | Velo Arena / Rizos Rebeldes | Poder Arena | 50 |  |
| 166 | 529 | Drilbur |  | Tierra | 60 | 85 | 40 | 30 | 45 | 68 | 328 | Ímpetu Arena / Poder Arena | Rompemoldes | 120 | Excadrill (nivel 31) |
| 167 | 530 | Excadrill |  | Tierra/Acero | 110 | 135 | 60 | 50 | 65 | 88 | 508 | Ímpetu Arena / Poder Arena | Rompemoldes | 60 |  |
| 168 | 524 | Roggenrola |  | Roca | 55 | 75 | 85 | 25 | 25 | 15 | 280 | Robustez / Armadura Frágil | Poder Arena | 255 | Boldore (nivel 25) |
| 169 | 525 | Boldore |  | Roca | 70 | 105 | 105 | 50 | 40 | 20 | 390 | Robustez / Armadura Frágil | Poder Arena | 120 | Gigalith (intercambio) |
| 170 | 526 | Gigalith |  | Roca | 85 | 135 | 130 | 60 | 80 | 25 | 515 | Robustez / Chorro Arena | Poder Arena | 45 |  |
| 171 | 532 | Timburr |  | Lucha | 75 | 80 | 55 | 25 | 35 | 35 | 305 | Agallas / Potencia Bruta | Puño Férreo | 180 | Gurdurr (nivel 25) |
| 172 | 533 | Gurdurr |  | Lucha | 85 | 105 | 85 | 40 | 50 | 40 | 405 | Agallas / Potencia Bruta | Puño Férreo | 90 | Conkeldurr (intercambio) |
| 173 | 534 | Conkeldurr |  | Lucha | 105 | 140 | 95 | 55 | 65 | 45 | 505 | Agallas / Potencia Bruta | Puño Férreo | 45 |  |
| 174 | 527 | Woobat |  | Psíquico/Volador | 65 | 45 | 43 | 55 | 43 | 72 | 323 | Ignorante / Zoquete | Simple | 190 | Swoobat (nivel con amistad) |
| 175 | 528 | Swoobat |  | Psíquico/Volador | 67 | 57 | 55 | 77 | 55 | 114 | 425 | Ignorante / Zoquete | Simple | 45 |  |
| 176 | 714 | Noibat |  | Volador/Dragón | 40 | 30 | 35 | 45 | 40 | 55 | 245 | Cacheo / Allanamiento | Telepatía | 190 | Noivern (nivel 48) |
| 177 | 715 | Noivern |  | Volador/Dragón | 85 | 70 | 80 | 97 | 80 | 123 | 535 | Cacheo / Allanamiento | Telepatía | 45 |  |
| 178 | 95 | Onix |  | Roca/Tierra | 35 | 45 | 160 | 30 | 45 | 70 | 385 | Cabeza Roca / Robustez | Armadura Frágil | 45 | Steelix (intercambio con objeto: Revest. Metálico) |
| 179 | 208 | Steelix |  | Acero/Tierra | 75 | 85 | 200 | 55 | 65 | 30 | 510 | Cabeza Roca / Robustez | Potencia Bruta | 25 |  |
| 180 | 846 | Arrokuda |  | Agua | 41 | 63 | 40 | 40 | 30 | 66 | 280 | Nado Rápido | Hélice Caudal | 255 | Barraskewda (nivel 26) |
| 181 | 847 | Barraskewda |  | Agua | 61 | 123 | 60 | 60 | 50 | 136 | 490 | Nado Rápido | Hélice Caudal | 60 |  |
| 182 | 52 | Meowth |  | Normal | 40 | 45 | 35 | 40 | 40 | 90 | 290 | Recogida / Experto | Nerviosismo | 255 | Persian (nivel 28) |
| 182 | 52 | Meowth | 1 | Siniestro | 40 | 35 | 35 | 50 | 40 | 90 | 290 | Recogida / Experto | Cobardía | 255 | Persian (forma 1) (nivel con amistad) |
| 182 | 52 | Meowth | 2 | Acero | 50 | 65 | 55 | 40 | 40 | 40 | 290 | Recogida / Garra Dura | Nerviosismo | 255 | Perrserker (nivel 28) |
| 183 | 863 | Perrserker |  | Acero | 70 | 110 | 100 | 50 | 60 | 50 | 440 | Armadura Batalla / Garra Dura | Alma Acerada | 90 |  |
| 184 | 53 | Persian |  | Normal | 65 | 70 | 60 | 65 | 65 | 115 | 440 | Flexibilidad / Experto | Nerviosismo | 90 |  |
| 184 | 53 | Persian | 1 | Siniestro | 65 | 60 | 60 | 75 | 65 | 115 | 440 | Pelaje Recio / Experto | Cobardía | 90 |  |
| 185 | 868 | Milcery |  | Hada | 45 | 40 | 40 | 50 | 61 | 34 | 270 | Velo Dulce | Velo Aroma | 200 | Alcremie (girar con un confite); Alcremie (forma 1) (girar con un confite); Alcremie (forma 2) (girar con un confite); Alcremie (forma 3) (girar con un confite); Alcremie (forma 4) (girar con un confite); Alcremie (forma 5) (girar con un confite); Alcremie (forma 6) (girar con un confite); Alcremie (forma 7) (girar con un confite); Alcremie (forma 8) (girar con un confite) |
| 186 | 869 | Alcremie |  | Hada | 65 | 60 | 75 | 110 | 121 | 64 | 495 | Velo Dulce | Velo Aroma | 100 |  |
| 187 | 742 | Cutiefly |  | Bicho/Hada | 40 | 45 | 40 | 55 | 40 | 84 | 304 | Recogemiel / Polvo Escudo | Velo Dulce | 190 | Ribombee (nivel 25) |
| 188 | 743 | Ribombee |  | Bicho/Hada | 60 | 55 | 60 | 95 | 70 | 124 | 464 | Recogemiel / Polvo Escudo | Velo Dulce | 75 |  |
| 189 | 597 | Ferroseed |  | Planta/Acero | 44 | 50 | 91 | 24 | 86 | 10 | 305 | Punta Acero | Punta Acero | 255 | Ferrothorn (nivel 40) |
| 190 | 598 | Ferrothorn |  | Planta/Acero | 74 | 94 | 131 | 54 | 116 | 20 | 489 | Punta Acero | Anticipación | 90 |  |
| 191 | 710 | Pumpkaboo |  | Fantasma/Planta | 49 | 66 | 70 | 44 | 55 | 51 | 335 | Recogida / Cacheo | Insomnio | 120 | Gourgeist (intercambio) |
| 192 | 711 | Gourgeist |  | Fantasma/Planta | 65 | 90 | 122 | 58 | 75 | 84 | 494 | Recogida / Cacheo | Insomnio | 60 |  |
| 193 | 172 | Pichu |  | Eléctrico | 20 | 40 | 15 | 35 | 35 | 60 | 205 | Elec. Estática | Pararrayos | 190 | Pikachu (nivel con amistad) |
| 194 | 25 | Pikachu |  | Eléctrico | 35 | 55 | 40 | 50 | 50 | 90 | 320 | Elec. Estática | Pararrayos | 190 | Raichu (objeto: Piedra Trueno) |
| 195 | 26 | Raichu |  | Eléctrico | 60 | 90 | 55 | 90 | 80 | 110 | 485 | Elec. Estática | Pararrayos | 75 |  |
| 196 | 133 | Eevee |  | Normal | 55 | 55 | 50 | 45 | 65 | 55 | 325 | Fuga / Adaptable | Anticipación | 45 | Leafeon (objeto: Piedra Hoja); Glaceon (objeto: Piedra Hielo); Jolteon (objeto: Piedra Trueno); Vaporeon (objeto: Piedra Agua); Flareon (objeto: Piedra Fuego); Sylveon (nivel con afecto y movimiento de un tipo: Hada); Espeon (amistad de día); Umbreon (amistad de noche) |
| 197 | 134 | Vaporeon |  | Agua | 130 | 65 | 60 | 110 | 95 | 65 | 525 | Absorbe Agua | Hidratación | 45 |  |
| 198 | 135 | Jolteon |  | Eléctrico | 65 | 65 | 60 | 110 | 95 | 130 | 525 | Absorbe Elec | Pies Rápidos | 45 |  |
| 199 | 136 | Flareon |  | Fuego | 65 | 130 | 60 | 95 | 110 | 65 | 525 | Absorbe Fuego | Agallas | 45 |  |
| 200 | 196 | Espeon |  | Psíquico | 65 | 65 | 60 | 130 | 95 | 110 | 525 | Sincronía | Espejo Mágico | 45 |  |
| 201 | 197 | Umbreon |  | Siniestro | 95 | 65 | 110 | 60 | 130 | 65 | 525 | Sincronía | Fuerza Mental | 45 |  |
| 202 | 470 | Leafeon |  | Planta | 65 | 110 | 130 | 60 | 65 | 95 | 525 | Defensa Hoja | Clorofila | 45 |  |
| 203 | 471 | Glaceon |  | Hielo | 65 | 60 | 110 | 130 | 95 | 65 | 525 | Manto Níveo | Gélido | 45 |  |
| 204 | 700 | Sylveon |  | Hada | 95 | 65 | 65 | 110 | 130 | 60 | 525 | Gran Encanto | Piel Feérica | 45 |  |
| 205 | 840 | Applin |  | Planta/Dragón | 40 | 40 | 80 | 40 | 40 | 20 | 260 | Maduración / Gula | Antibalas | 255 | Flapple (objeto: Manzana Ácida); Appletun (objeto: Manzana Dulce) |
| 206 | 841 | Flapple |  | Planta/Dragón | 70 | 110 | 80 | 95 | 60 | 70 | 485 | Maduración / Gula | Entusiasmo | 45 |  |
| 207 | 842 | Appletun |  | Planta/Dragón | 110 | 85 | 80 | 100 | 80 | 30 | 485 | Maduración / Gula | Sebo | 45 |  |
| 208 | 677 | Espurr |  | Psíquico | 62 | 48 | 54 | 63 | 60 | 68 | 355 | Vista Lince / Allanamiento | Ritmo Propio | 190 | Meowstic (nivel (macho) 25); Meowstic (forma 1) (nivel (hembra) 25) |
| 209 | 678 | Meowstic |  | Psíquico | 74 | 48 | 76 | 83 | 81 | 104 | 466 | Vista Lince / Allanamiento | Bromista | 75 |  |
| 210 | 684 | Swirlix |  | Hada | 62 | 48 | 66 | 59 | 57 | 49 | 341 | Velo Dulce | Liviano | 200 | Slurpuff (intercambio con objeto: Dulce de Nata) |
| 211 | 685 | Slurpuff |  | Hada | 82 | 80 | 86 | 85 | 75 | 72 | 480 | Velo Dulce | Liviano | 140 |  |
| 212 | 682 | Spritzee |  | Hada | 78 | 52 | 60 | 63 | 65 | 23 | 341 | Alma Cura | Velo Aroma | 200 | Aromatisse (intercambio con objeto: Saquito Fragante) |
| 213 | 683 | Aromatisse |  | Hada | 101 | 72 | 72 | 99 | 89 | 29 | 462 | Alma Cura | Velo Aroma | 140 |  |
| 214 | 751 | Dewpider |  | Agua/Bicho | 38 | 40 | 52 | 40 | 72 | 27 | 269 | Pompa | Absorbe Agua | 200 | Araquanid (nivel 22) |
| 215 | 752 | Araquanid |  | Agua/Bicho | 68 | 70 | 92 | 50 | 132 | 42 | 454 | Pompa | Absorbe Agua | 100 |  |
| 216 | 360 | Wynaut |  | Psíquico | 95 | 23 | 48 | 23 | 48 | 23 | 260 | Sombra Trampa | Telepatía | 125 | Wobbuffet (nivel 15) |
| 217 | 202 | Wobbuffet |  | Psíquico | 190 | 33 | 58 | 33 | 58 | 33 | 405 | Sombra Trampa | Telepatía | 45 |  |
| 218 | 83 | Farfetch’d |  | Normal/Volador | 52 | 90 | 55 | 58 | 62 | 60 | 377 | Vista Lince / Fuerza Mental | Competitivo | 45 |  |
| 218 | 83 | Farfetch’d | 1 | Lucha | 52 | 95 | 55 | 58 | 62 | 55 | 377 | Impasible | Intrépido | 45 | Sirfetch’d (3 golpes críticos en un combate) |
| 219 | 865 | Sirfetch’d |  | Lucha | 62 | 135 | 95 | 68 | 82 | 65 | 507 | Impasible | Intrépido | 45 |  |
| 220 | 170 | Chinchou |  | Agua/Eléctrico | 75 | 38 | 38 | 56 | 56 | 67 | 330 | Absorbe Elec / Iluminación | Absorbe Agua | 190 | Lanturn (nivel 27) |
| 221 | 171 | Lanturn |  | Agua/Eléctrico | 125 | 58 | 58 | 76 | 76 | 67 | 460 | Absorbe Elec / Iluminación | Absorbe Agua | 75 |  |
| 222 | 453 | Croagunk |  | Veneno/Lucha | 48 | 61 | 40 | 61 | 40 | 50 | 300 | Anticipación / Piel Seca | Toque Tóxico | 140 | Toxicroak (nivel 37) |
| 223 | 454 | Toxicroak |  | Veneno/Lucha | 83 | 106 | 65 | 86 | 65 | 85 | 490 | Anticipación / Piel Seca | Toque Tóxico | 75 |  |
| 224 | 559 | Scraggy |  | Siniestro/Lucha | 50 | 75 | 70 | 35 | 70 | 48 | 348 | Mudar / Autoestima | Intimidación | 180 | Scrafty (nivel 39) |
| 225 | 560 | Scrafty |  | Siniestro/Lucha | 65 | 90 | 115 | 45 | 115 | 58 | 488 | Mudar / Autoestima | Intimidación | 90 |  |
| 226 | 618 | Stunfisk |  | Tierra/Eléctrico | 109 | 66 | 84 | 81 | 99 | 32 | 471 | Elec. Estática / Flexibilidad | Velo Arena | 75 |  |
| 227 | 213 | Shuckle |  | Bicho/Roca | 20 | 10 | 230 | 10 | 230 | 5 | 505 | Robustez / Gula | Respondón | 190 |  |
| 228 | 339 | Barboach |  | Agua/Tierra | 50 | 48 | 43 | 46 | 41 | 60 | 288 | Despiste / Anticipación | Hidratación | 190 | Whiscash (nivel 30) |
| 229 | 340 | Whiscash |  | Agua/Tierra | 110 | 78 | 73 | 76 | 71 | 60 | 468 | Despiste / Anticipación | Hidratación | 75 |  |
| 230 | 422 | Shellos |  | Agua | 76 | 48 | 48 | 57 | 62 | 34 | 325 | Viscosidad / Colector | Poder Arena | 190 | Gastrodon (nivel 30) |
| 231 | 423 | Gastrodon |  | Agua/Tierra | 111 | 83 | 68 | 92 | 82 | 39 | 475 | Viscosidad / Colector | Poder Arena | 75 |  |
| 232 | 767 | Wimpod |  | Bicho/Agua | 25 | 35 | 40 | 20 | 30 | 80 | 230 | Huida | Huida | 90 | Golisopod (nivel 30) |
| 233 | 768 | Golisopod |  | Bicho/Agua | 75 | 125 | 140 | 60 | 90 | 40 | 530 | Retirada | Retirada | 45 |  |
| 234 | 688 | Binacle |  | Roca/Agua | 42 | 52 | 67 | 39 | 56 | 50 | 306 | Garra Dura / Francotirador | Hurto | 120 | Barbaracle (nivel 39) |
| 235 | 689 | Barbaracle |  | Roca/Agua | 72 | 105 | 115 | 54 | 86 | 68 | 500 | Garra Dura / Francotirador | Hurto | 45 |  |
| 236 | 222 | Corsola |  | Agua/Roca | 65 | 55 | 95 | 65 | 95 | 35 | 410 | Entusiasmo / Cura Natural | Regeneración | 60 |  |
| 236 | 222 | Corsola | 1 | Fantasma | 60 | 55 | 100 | 65 | 100 | 30 | 410 | Armadura Frágil | Cuerpo Maldito | 60 | Cursola (nivel 38) |
| 237 | 864 | Cursola |  | Fantasma | 60 | 95 | 50 | 145 | 130 | 30 | 510 | Armadura Frágil | Cuerpo Mortal | 30 |  |
| 238 | 859 | Impidimp |  | Siniestro/Hada | 45 | 45 | 30 | 55 | 40 | 50 | 265 | Bromista / Cacheo | Hurto | 255 | Morgrem (nivel 32) |
| 239 | 860 | Morgrem |  | Siniestro/Hada | 65 | 60 | 45 | 75 | 55 | 70 | 370 | Bromista / Cacheo | Hurto | 120 | Grimmsnarl (nivel 42) |
| 240 | 861 | Grimmsnarl |  | Siniestro/Hada | 95 | 120 | 65 | 95 | 75 | 60 | 510 | Bromista / Cacheo | Hurto | 45 |  |
| 241 | 856 | Hatenna |  | Psíquico | 42 | 30 | 45 | 56 | 53 | 39 | 265 | Alma Cura / Anticipación | Espejo Mágico | 235 | Hattrem (nivel 32) |
| 242 | 857 | Hattrem |  | Psíquico | 57 | 40 | 65 | 86 | 73 | 49 | 370 | Alma Cura / Anticipación | Espejo Mágico | 120 | Hatterene (nivel 42) |
| 243 | 858 | Hatterene |  | Psíquico/Hada | 57 | 90 | 95 | 136 | 103 | 29 | 510 | Alma Cura / Anticipación | Espejo Mágico | 45 |  |
| 244 | 757 | Salandit |  | Veneno/Fuego | 48 | 44 | 40 | 71 | 40 | 77 | 320 | Corrosión | Despiste | 120 | Salazzle (nivel (hembra) 33) |
| 245 | 758 | Salazzle |  | Veneno/Fuego | 68 | 64 | 60 | 111 | 60 | 117 | 480 | Corrosión | Despiste | 45 |  |
| 246 | 624 | Pawniard |  | Siniestro/Acero | 45 | 85 | 70 | 40 | 40 | 60 | 340 | Competitivo / Fuerza Mental | Presión | 120 | Bisharp (nivel 52) |
| 247 | 625 | Bisharp |  | Siniestro/Acero | 65 | 125 | 100 | 60 | 70 | 70 | 490 | Competitivo / Fuerza Mental | Presión | 45 |  |
| 248 | 538 | Throh |  | Lucha | 120 | 100 | 85 | 30 | 85 | 45 | 465 | Agallas / Fuerza Mental | Rompemoldes | 45 |  |
| 249 | 539 | Sawk |  | Lucha | 75 | 125 | 75 | 30 | 75 | 85 | 465 | Robustez / Fuerza Mental | Rompemoldes | 45 |  |
| 250 | 109 | Koffing |  | Veneno | 40 | 65 | 95 | 60 | 45 | 35 | 340 | Levitación / Gas Reactivo | Hedor | 190 | Weezing (forma 1) (nivel 35) |
| 251 | 110 | Weezing |  | Veneno | 65 | 90 | 120 | 85 | 70 | 60 | 490 | Levitación / Gas Reactivo | Hedor | 60 |  |
| 252 | 438 | Bonsly |  | Roca | 50 | 80 | 95 | 10 | 45 | 10 | 290 | Robustez / Cabeza Roca | Cobardía | 255 | Sudowoodo (nivel sabiendo el movimiento: Mimético) |
| 253 | 185 | Sudowoodo |  | Roca | 70 | 100 | 115 | 30 | 65 | 30 | 410 | Robustez / Cabeza Roca | Cobardía | 65 |  |
| 254 | 173 | Cleffa |  | Hada | 50 | 25 | 28 | 45 | 55 | 15 | 218 | Gran Encanto / Muro Mágico | Compiescolta | 150 | Clefairy (nivel con amistad) |
| 255 | 35 | Clefairy |  | Hada | 70 | 45 | 48 | 60 | 65 | 35 | 323 | Gran Encanto / Muro Mágico | Compiescolta | 150 | Clefable (objeto: Piedra Lunar) |
| 256 | 36 | Clefable |  | Hada | 95 | 70 | 73 | 95 | 90 | 60 | 483 | Gran Encanto / Muro Mágico | Ignorante | 25 |  |
| 257 | 175 | Togepi |  | Hada | 35 | 20 | 65 | 40 | 65 | 20 | 245 | Entusiasmo / Dicha | Afortunado | 190 | Togetic (nivel con amistad) |
| 258 | 176 | Togetic |  | Hada/Volador | 55 | 40 | 85 | 80 | 105 | 40 | 405 | Entusiasmo / Dicha | Afortunado | 75 | Togekiss (objeto: Piedra Día) |
| 259 | 468 | Togekiss |  | Hada/Volador | 85 | 50 | 95 | 120 | 115 | 80 | 545 | Entusiasmo / Dicha | Afortunado | 30 |  |
| 260 | 446 | Munchlax |  | Normal | 135 | 85 | 40 | 40 | 85 | 5 | 390 | Recogida / Sebo | Gula | 50 | Snorlax (nivel con amistad) |
| 261 | 143 | Snorlax |  | Normal | 160 | 110 | 65 | 65 | 110 | 30 | 540 | Inmunidad / Sebo | Gula | 25 |  |
| 262 | 546 | Cottonee |  | Planta/Hada | 40 | 27 | 60 | 37 | 50 | 66 | 280 | Bromista / Allanamiento | Clorofila | 190 | Whimsicott (objeto: Piedra Solar) |
| 263 | 547 | Whimsicott |  | Planta/Hada | 60 | 67 | 85 | 77 | 75 | 116 | 480 | Bromista / Allanamiento | Clorofila | 75 |  |
| 264 | 111 | Rhyhorn |  | Tierra/Roca | 80 | 85 | 95 | 30 | 30 | 25 | 345 | Pararrayos / Cabeza Roca | Audaz | 120 | Rhydon (nivel 42) |
| 265 | 112 | Rhydon |  | Tierra/Roca | 105 | 130 | 120 | 45 | 45 | 40 | 485 | Pararrayos / Cabeza Roca | Audaz | 60 | Rhyperior (intercambio con objeto: Protector) |
| 266 | 464 | Rhyperior |  | Tierra/Roca | 115 | 140 | 130 | 55 | 55 | 40 | 535 | Pararrayos / Roca Sólida | Audaz | 30 |  |
| 267 | 574 | Gothita |  | Psíquico | 45 | 30 | 50 | 55 | 65 | 45 | 290 | Cacheo / Tenacidad | Sombra Trampa | 200 | Gothorita (nivel 32) |
| 268 | 575 | Gothorita |  | Psíquico | 60 | 45 | 70 | 75 | 85 | 55 | 390 | Cacheo / Tenacidad | Sombra Trampa | 100 | Gothitelle (nivel 41) |
| 269 | 576 | Gothitelle |  | Psíquico | 70 | 55 | 95 | 95 | 110 | 65 | 490 | Cacheo / Tenacidad | Sombra Trampa | 50 |  |
| 270 | 577 | Solosis |  | Psíquico | 45 | 30 | 40 | 105 | 50 | 20 | 290 | Funda / Muro Mágico | Regeneración | 200 | Duosion (nivel 32) |
| 271 | 578 | Duosion |  | Psíquico | 65 | 40 | 50 | 125 | 60 | 30 | 370 | Funda / Muro Mágico | Regeneración | 100 | Reuniclus (nivel 41) |
| 272 | 579 | Reuniclus |  | Psíquico | 110 | 65 | 75 | 125 | 85 | 30 | 490 | Funda / Muro Mágico | Regeneración | 50 |  |
| 273 | 588 | Karrablast |  | Bicho | 50 | 75 | 45 | 40 | 45 | 60 | 315 | Enjambre / Mudar | Indefenso | 200 | Escavalier (intercambio con Karrablast/Shelmet) |
| 274 | 589 | Escavalier |  | Bicho/Acero | 70 | 135 | 105 | 60 | 105 | 20 | 495 | Enjambre / Caparazón | Funda | 75 |  |
| 275 | 616 | Shelmet |  | Bicho | 50 | 40 | 85 | 40 | 65 | 25 | 305 | Hidratación / Caparazón | Funda | 200 | Accelgor (intercambio con Karrablast/Shelmet) |
| 276 | 617 | Accelgor |  | Bicho | 80 | 70 | 40 | 100 | 60 | 145 | 495 | Hidratación / Viscosidad | Liviano | 75 |  |
| 277 | 605 | Elgyem |  | Psíquico | 55 | 55 | 55 | 85 | 55 | 30 | 335 | Telepatía / Sincronía | Cálculo Final | 255 | Beheeyem (nivel 42) |
| 278 | 606 | Beheeyem |  | Psíquico | 75 | 75 | 75 | 125 | 95 | 40 | 485 | Telepatía / Sincronía | Cálculo Final | 90 |  |
| 279 | 613 | Cubchoo |  | Hielo | 55 | 70 | 40 | 60 | 40 | 40 | 305 | Manto Níveo / Quitanieves | Cobardía | 120 | Beartic (nivel 37) |
| 280 | 614 | Beartic |  | Hielo | 95 | 130 | 80 | 70 | 80 | 50 | 505 | Manto Níveo / Quitanieves | Nado Rápido | 60 |  |
| 281 | 627 | Rufflet |  | Normal/Volador | 70 | 83 | 50 | 37 | 50 | 60 | 350 | Vista Lince / Potencia Bruta | Entusiasmo | 190 | Braviary (nivel 54) |
| 282 | 628 | Braviary |  | Normal/Volador | 100 | 123 | 75 | 57 | 75 | 80 | 510 | Vista Lince / Potencia Bruta | Competitivo | 60 |  |
| 283 | 629 | Vullaby |  | Siniestro/Volador | 70 | 55 | 75 | 45 | 65 | 60 | 370 | Sacapecho / Funda | Armadura Frágil | 190 | Mandibuzz (nivel 54) |
| 284 | 630 | Mandibuzz |  | Siniestro/Volador | 110 | 65 | 105 | 55 | 95 | 80 | 510 | Sacapecho / Funda | Armadura Frágil | 60 |  |
| 285 | 451 | Skorupi |  | Veneno/Bicho | 40 | 50 | 90 | 30 | 55 | 65 | 330 | Armadura Batalla / Francotirador | Vista Lince | 120 | Drapion (nivel 40) |
| 286 | 452 | Drapion |  | Veneno/Siniestro | 70 | 90 | 110 | 60 | 75 | 95 | 500 | Armadura Batalla / Francotirador | Vista Lince | 45 |  |
| 287 | 607 | Litwick |  | Fantasma/Fuego | 50 | 30 | 55 | 65 | 55 | 20 | 275 | Absorbe Fuego / Cuerpo Llama | Allanamiento | 190 | Lampent (nivel 41) |
| 288 | 608 | Lampent |  | Fantasma/Fuego | 60 | 40 | 60 | 95 | 60 | 55 | 370 | Absorbe Fuego / Cuerpo Llama | Allanamiento | 90 | Chandelure (objeto: Piedra Noche) |
| 289 | 609 | Chandelure |  | Fantasma/Fuego | 60 | 55 | 90 | 145 | 90 | 80 | 520 | Absorbe Fuego / Cuerpo Llama | Allanamiento | 45 |  |
| 290 | 686 | Inkay |  | Siniestro/Psíquico | 53 | 54 | 53 | 37 | 46 | 45 | 288 | Respondón / Ventosas | Allanamiento | 190 | Malamar (nivel con la consola del revés 30) |
| 291 | 687 | Malamar |  | Siniestro/Psíquico | 86 | 92 | 88 | 68 | 75 | 73 | 482 | Respondón / Ventosas | Allanamiento | 80 |  |
| 292 | 215 | Sneasel |  | Siniestro/Hielo | 55 | 95 | 55 | 35 | 75 | 115 | 430 | Fuerza Mental / Vista Lince | Hurto | 60 | Weavile (nivel con objeto de noche: Garra Afilada) |
| 293 | 461 | Weavile |  | Siniestro/Hielo | 70 | 120 | 65 | 45 | 85 | 125 | 510 | Presión | Hurto | 45 |  |
| 294 | 302 | Sableye |  | Siniestro/Fantasma | 50 | 75 | 75 | 65 | 65 | 50 | 380 | Vista Lince / Rezagado | Bromista | 45 |  |
| 295 | 303 | Mawile |  | Acero/Hada | 50 | 85 | 85 | 55 | 55 | 50 | 380 | Corte Fuerte / Intimidación | Potencia Bruta | 45 |  |
| 296 | 556 | Maractus |  | Planta | 75 | 86 | 67 | 106 | 67 | 60 | 461 | Absorbe Agua / Clorofila | Colector | 255 |  |
| 297 | 561 | Sigilyph |  | Psíquico/Volador | 72 | 58 | 80 | 103 | 80 | 97 | 490 | Piel Milagro / Muro Mágico | Cromolente | 45 |  |
| 298 | 447 | Riolu |  | Lucha | 40 | 70 | 40 | 35 | 40 | 60 | 285 | Impasible / Fuerza Mental | Bromista | 75 | Lucario (amistad de día) |
| 299 | 448 | Lucario |  | Lucha/Acero | 70 | 110 | 70 | 115 | 70 | 90 | 525 | Impasible / Fuerza Mental | Justiciero | 45 |  |
| 300 | 324 | Torkoal |  | Fuego | 70 | 85 | 140 | 85 | 70 | 20 | 470 | Humo Blanco / Sequía | Caparazón | 90 |  |
| 301 | 778 | Mimikyu |  | Fantasma/Hada | 55 | 90 | 80 | 50 | 105 | 96 | 476 | Disfraz | Disfraz | 45 |  |
| 302 | 878 | Cufant |  | Acero | 72 | 80 | 49 | 40 | 49 | 40 | 330 | Potencia Bruta | Metal Pesado | 190 | Copperajah (nivel 34) |
| 303 | 879 | Copperajah |  | Acero | 122 | 130 | 69 | 80 | 69 | 30 | 500 | Potencia Bruta | Metal Pesado | 90 |  |
| 304 | 211 | Qwilfish |  | Agua/Veneno | 65 | 95 | 85 | 55 | 55 | 85 | 440 | Punto Tóxico / Nado Rápido | Intimidación | 45 |  |
| 305 | 592 | Frillish |  | Agua/Fantasma | 55 | 40 | 50 | 65 | 85 | 40 | 335 | Absorbe Agua / Cuerpo Maldito | Humedad | 190 | Jellicent (nivel 40) |
| 306 | 593 | Jellicent |  | Agua/Fantasma | 100 | 60 | 70 | 85 | 105 | 60 | 480 | Absorbe Agua / Cuerpo Maldito | Humedad | 60 |  |
| 307 | 747 | Mareanie |  | Veneno/Agua | 50 | 53 | 62 | 43 | 52 | 45 | 305 | Ensañamiento / Flexibilidad | Regeneración | 190 | Toxapex (nivel 38) |
| 308 | 748 | Toxapex |  | Veneno/Agua | 50 | 63 | 152 | 53 | 142 | 35 | 495 | Ensañamiento / Flexibilidad | Regeneración | 75 |  |
| 309 | 845 | Cramorant |  | Volador/Agua | 70 | 85 | 55 | 85 | 95 | 85 | 475 | Tragamisil | Tragamisil | 45 |  |
| 310 | 848 | Toxel |  | Eléctrico/Veneno | 40 | 38 | 35 | 54 | 35 | 40 | 242 | Cobardía / Elec. Estática | Zoquete | 75 | Toxtricity (nivel (naturaleza Aguda) 30); Toxtricity (forma 1) (nivel (naturaleza Grave) 30) |
| 311 | 849 | Toxtricity |  | Eléctrico/Veneno | 75 | 98 | 70 | 114 | 70 | 75 | 502 | Punk Rock / Más | Experto | 45 |  |
| 312 | 843 | Silicobra |  | Tierra | 52 | 57 | 75 | 35 | 50 | 46 | 315 | Expulsarena / Mudar | Velo Arena | 255 | Sandaconda (nivel 36) |
| 313 | 844 | Sandaconda |  | Tierra | 72 | 107 | 125 | 65 | 70 | 71 | 510 | Expulsarena / Mudar | Velo Arena | 120 |  |
| 314 | 449 | Hippopotas |  | Tierra | 68 | 72 | 78 | 38 | 42 | 32 | 330 | Chorro Arena | Poder Arena | 140 | Hippowdon (nivel 34) |
| 315 | 450 | Hippowdon |  | Tierra | 108 | 112 | 118 | 68 | 72 | 47 | 525 | Chorro Arena | Poder Arena | 60 |  |
| 316 | 632 | Durant |  | Bicho/Acero | 58 | 109 | 112 | 48 | 48 | 109 | 484 | Enjambre / Entusiasmo | Pereza | 90 |  |
| 317 | 631 | Heatmor |  | Fuego | 85 | 97 | 66 | 105 | 66 | 65 | 484 | Gula / Absorbe Fuego | Humo Blanco | 90 |  |
| 318 | 694 | Helioptile |  | Eléctrico/Normal | 44 | 38 | 33 | 61 | 43 | 70 | 289 | Piel Seca / Velo Arena | Poder Solar | 190 | Heliolisk (objeto: Piedra Solar) |
| 319 | 695 | Heliolisk |  | Eléctrico/Normal | 62 | 55 | 52 | 109 | 94 | 109 | 481 | Piel Seca / Velo Arena | Poder Solar | 75 |  |
| 320 | 701 | Hawlucha |  | Lucha/Volador | 78 | 92 | 75 | 74 | 63 | 118 | 500 | Flexibilidad / Liviano | Rompemoldes | 100 |  |
| 321 | 328 | Trapinch |  | Tierra | 45 | 100 | 45 | 45 | 45 | 10 | 290 | Corte Fuerte / Trampa Arena | Potencia Bruta | 255 | Vibrava (nivel 35) |
| 322 | 329 | Vibrava |  | Tierra/Dragón | 50 | 70 | 50 | 50 | 50 | 70 | 340 | Levitación | Levitación | 120 | Flygon (nivel 45) |
| 323 | 330 | Flygon |  | Tierra/Dragón | 80 | 100 | 80 | 80 | 80 | 100 | 520 | Levitación | Levitación | 45 |  |
| 324 | 610 | Axew |  | Dragón | 46 | 87 | 60 | 30 | 40 | 57 | 320 | Rivalidad / Rompemoldes | Nerviosismo | 75 | Fraxure (nivel 38) |
| 325 | 611 | Fraxure |  | Dragón | 66 | 117 | 70 | 40 | 50 | 67 | 410 | Rivalidad / Rompemoldes | Nerviosismo | 60 | Haxorus (nivel 48) |
| 326 | 612 | Haxorus |  | Dragón | 76 | 147 | 90 | 60 | 70 | 97 | 540 | Rivalidad / Rompemoldes | Nerviosismo | 45 |  |
| 327 | 562 | Yamask |  | Fantasma | 38 | 30 | 85 | 55 | 65 | 30 | 303 | Momia | Momia | 190 | Cofagrigus (nivel 34) |
| 327 | 562 | Yamask | 1 | Tierra/Fantasma | 38 | 55 | 85 | 30 | 65 | 30 | 303 | Alma Errante | Alma Errante | 190 | Runerigus (perder 49 PS y pasar bajo el arco) |
| 328 | 867 | Runerigus |  | Tierra/Fantasma | 58 | 95 | 145 | 50 | 105 | 30 | 483 | Alma Errante | Alma Errante | 90 |  |
| 329 | 563 | Cofagrigus |  | Fantasma | 58 | 50 | 145 | 95 | 105 | 30 | 483 | Momia | Momia | 90 |  |
| 330 | 679 | Honedge |  | Acero/Fantasma | 45 | 80 | 100 | 35 | 37 | 28 | 325 | Indefenso | Indefenso | 180 | Doublade (nivel 35) |
| 331 | 680 | Doublade |  | Acero/Fantasma | 59 | 110 | 150 | 45 | 49 | 35 | 448 | Indefenso | Indefenso | 90 | Aegislash (objeto: Piedra Noche) |
| 332 | 681 | Aegislash |  | Acero/Fantasma | 60 | 50 | 140 | 50 | 140 | 60 | 500 | Cambio Táctico | Cambio Táctico | 45 |  |
| 333 | 77 | Ponyta |  | Fuego | 50 | 85 | 55 | 65 | 65 | 90 | 410 | Fuga / Absorbe Fuego | Cuerpo Llama | 190 | Rapidash (nivel 40) |
| 333 | 77 | Ponyta | 1 | Psíquico | 50 | 85 | 55 | 65 | 65 | 90 | 410 | Fuga / Velo Pastel | Anticipación | 190 | Rapidash (forma 1) (nivel 40) |
| 334 | 78 | Rapidash |  | Fuego | 65 | 100 | 70 | 80 | 80 | 105 | 500 | Fuga / Absorbe Fuego | Cuerpo Llama | 60 |  |
| 334 | 78 | Rapidash | 1 | Psíquico/Hada | 65 | 100 | 70 | 80 | 80 | 105 | 500 | Fuga / Velo Pastel | Anticipación | 60 |  |
| 335 | 854 | Sinistea |  | Fantasma | 40 | 45 | 45 | 74 | 54 | 50 | 308 | Armadura Frágil | Cuerpo Maldito | 120 | Polteageist (objeto: Tetera Agrietada) |
| 336 | 855 | Polteageist |  | Fantasma | 60 | 65 | 65 | 134 | 114 | 70 | 508 | Armadura Frágil | Cuerpo Maldito | 60 |  |
| 337 | 876 | Indeedee |  | Psíquico/Normal | 60 | 65 | 55 | 105 | 95 | 95 | 475 | Fuerza Mental / Sincronía | Psicogénesis | 30 |  |
| 338 | 708 | Phantump |  | Fantasma/Planta | 43 | 70 | 48 | 50 | 60 | 38 | 309 | Cura Natural / Cacheo | Cosecha | 120 | Trevenant (intercambio) |
| 339 | 709 | Trevenant |  | Fantasma/Planta | 85 | 110 | 76 | 65 | 82 | 56 | 474 | Cura Natural / Cacheo | Cosecha | 60 |  |
| 340 | 755 | Morelull |  | Planta/Hada | 40 | 35 | 55 | 65 | 75 | 15 | 285 | Iluminación / Efecto Espora | Cura Lluvia | 190 | Shiinotic (nivel 24) |
| 341 | 756 | Shiinotic |  | Planta/Hada | 60 | 45 | 80 | 90 | 100 | 30 | 405 | Iluminación / Efecto Espora | Cura Lluvia | 75 |  |
| 342 | 765 | Oranguru |  | Normal/Psíquico | 90 | 60 | 80 | 90 | 110 | 60 | 490 | Fuerza Mental / Telepatía | Simbiosis | 45 |  |
| 343 | 766 | Passimian |  | Lucha | 100 | 120 | 90 | 40 | 60 | 80 | 490 | Receptor | Competitivo | 45 |  |
| 344 | 877 | Morpeko |  | Eléctrico/Siniestro | 58 | 95 | 58 | 70 | 58 | 97 | 436 | Mutapetito | Mutapetito | 180 |  |
| 345 | 870 | Falinks |  | Lucha | 65 | 100 | 100 | 70 | 60 | 75 | 470 | Armadura Batalla | Competitivo | 45 |  |
| 346 | 780 | Drampa |  | Normal/Dragón | 78 | 60 | 85 | 135 | 91 | 36 | 485 | Cólera / Herbívoro | Aclimatación | 70 |  |
| 347 | 776 | Turtonator |  | Fuego/Dragón | 60 | 78 | 135 | 91 | 85 | 36 | 485 | Caparazón | Caparazón | 70 |  |
| 348 | 777 | Togedemaru |  | Eléctrico/Acero | 65 | 98 | 63 | 40 | 73 | 96 | 435 | Punta Acero / Pararrayos | Robustez | 180 |  |
| 349 | 872 | Snom |  | Hielo/Bicho | 30 | 25 | 35 | 45 | 30 | 20 | 185 | Polvo Escudo | Escama de Hielo | 190 | Frosmoth (amistad de noche) |
| 350 | 873 | Frosmoth |  | Hielo/Bicho | 70 | 65 | 60 | 125 | 90 | 65 | 475 | Polvo Escudo | Escama de Hielo | 75 |  |
| 351 | 852 | Clobbopus |  | Lucha | 50 | 68 | 60 | 50 | 50 | 32 | 310 | Flexibilidad | Experto | 180 | Grapploct (nivel sabiendo el movimiento: Mofa) |
| 352 | 853 | Grapploct |  | Lucha | 80 | 118 | 90 | 70 | 80 | 42 | 480 | Flexibilidad | Experto | 45 |  |
| 353 | 871 | Pincurchin |  | Eléctrico | 48 | 101 | 95 | 91 | 85 | 15 | 435 | Pararrayos | Electrogénesis | 75 |  |
| 354 | 458 | Mantyke |  | Agua/Volador | 45 | 20 | 50 | 60 | 120 | 50 | 345 | Nado Rápido / Absorbe Agua | Velo Agua | 25 | Mantine (nivel con un compañero: Remoraid) |
| 355 | 226 | Mantine |  | Agua/Volador | 85 | 40 | 70 | 80 | 140 | 70 | 485 | Nado Rápido / Absorbe Agua | Velo Agua | 25 |  |
| 356 | 320 | Wailmer |  | Agua | 130 | 70 | 35 | 70 | 35 | 60 | 400 | Velo Agua / Despiste | Presión | 125 | Wailord (nivel 40) |
| 357 | 321 | Wailord |  | Agua | 170 | 90 | 45 | 90 | 45 | 60 | 500 | Velo Agua / Despiste | Presión | 60 |  |
| 358 | 712 | Bergmite |  | Hielo | 55 | 69 | 85 | 32 | 35 | 28 | 304 | Ritmo Propio / Gélido | Robustez | 190 | Avalugg (nivel 37) |
| 359 | 713 | Avalugg |  | Hielo | 95 | 117 | 184 | 44 | 46 | 28 | 514 | Ritmo Propio / Gélido | Robustez | 55 |  |
| 360 | 781 | Dhelmise |  | Fantasma/Planta | 70 | 131 | 100 | 86 | 90 | 40 | 517 | Acero Templado | Acero Templado | 25 |  |
| 361 | 131 | Lapras |  | Agua/Hielo | 130 | 85 | 80 | 85 | 95 | 60 | 535 | Absorbe Agua / Caparazón | Hidratación | 45 |  |
| 362 | 337 | Lunatone |  | Roca/Psíquico | 90 | 55 | 65 | 95 | 85 | 70 | 460 | Levitación | Levitación | 45 |  |
| 363 | 338 | Solrock |  | Roca/Psíquico | 90 | 95 | 85 | 55 | 65 | 70 | 460 | Levitación | Levitación | 45 |  |
| 364 | 439 | Mime Jr. |  | Psíquico/Hada | 20 | 25 | 45 | 70 | 90 | 60 | 310 | Insonorizar / Filtro | Experto | 145 | Mr. Mime (forma 1) (nivel sabiendo el movimiento: Mimético) |
| 365 | 122 | Mr. Mime |  | Psíquico/Hada | 40 | 45 | 65 | 100 | 120 | 90 | 460 | Insonorizar / Filtro | Experto | 45 |  |
| 365 | 122 | Mr. Mime | 1 | Hielo/Psíquico | 50 | 65 | 65 | 90 | 90 | 100 | 460 | Espíritu Vital / Antibarrera | Gélido | 45 | Mr. Rime (nivel 42) |
| 366 | 866 | Mr. Rime |  | Hielo/Psíquico | 80 | 85 | 75 | 110 | 100 | 70 | 520 | Tumbos / Antibarrera | Gélido | 45 |  |
| 367 | 554 | Darumaka |  | Fuego | 70 | 90 | 45 | 15 | 45 | 50 | 315 | Entusiasmo | Fuerza Mental | 120 | Darmanitan (nivel 35) |
| 367 | 554 | Darumaka | 1 | Hielo | 70 | 90 | 45 | 15 | 45 | 50 | 315 | Entusiasmo | Fuerza Mental | 120 | Darmanitan (forma 2) (objeto: Piedra Hielo) |
| 368 | 555 | Darmanitan |  | Fuego | 105 | 140 | 55 | 30 | 55 | 95 | 480 | Potencia Bruta | Modo Daruma | 60 |  |
| 368 | 555 | Darmanitan | 2 | Hielo | 105 | 140 | 55 | 30 | 55 | 95 | 480 | Monotema | Modo Daruma | 60 |  |
| 368 | 555 | Darmanitan | 3 | Hielo/Fuego | 105 | 160 | 55 | 30 | 55 | 135 | 540 | Monotema | Modo Daruma | 60 |  |
| 369 | 874 | Stonjourner |  | Roca | 100 | 125 | 135 | 20 | 20 | 70 | 470 | Fuente Energía | Fuente Energía | 60 |  |
| 370 | 875 | Eiscue |  | Hielo | 75 | 80 | 110 | 65 | 90 | 50 | 470 | Cara de Hielo | Cara de Hielo | 60 |  |
| 371 | 884 | Duraludon |  | Acero/Dragón | 70 | 95 | 115 | 120 | 50 | 85 | 535 | Metal Liviano / Metal Pesado | Acérrimo | 45 |  |
| 372 | 479 | Rotom |  | Eléctrico/Fantasma | 50 | 50 | 77 | 95 | 77 | 91 | 440 | Levitación | Levitación | 45 |  |
| 373 | 132 | Ditto |  | Normal | 48 | 48 | 48 | 48 | 48 | 48 | 288 | Flexibilidad | Impostor | 35 |  |
| 374 | 880 | Dracozolt |  | Eléctrico/Dragón | 90 | 100 | 90 | 80 | 70 | 75 | 505 | Absorbe Elec / Entusiasmo | Ímpetu Arena | 45 |  |
| 375 | 881 | Arctozolt |  | Eléctrico/Hielo | 90 | 100 | 90 | 90 | 80 | 55 | 505 | Absorbe Elec / Elec. Estática | Quitanieves | 45 |  |
| 376 | 882 | Dracovish |  | Agua/Dragón | 90 | 90 | 100 | 70 | 80 | 75 | 505 | Absorbe Agua / Mandíbula Fuerte | Ímpetu Arena | 45 |  |
| 377 | 883 | Arctovish |  | Agua/Hielo | 90 | 90 | 100 | 80 | 90 | 55 | 505 | Absorbe Agua / Gélido | Quitanieves | 45 |  |
| 378 | 4 | Charmander |  | Fuego | 39 | 52 | 43 | 60 | 50 | 65 | 309 | Mar Llamas | Poder Solar | 45 | Charmeleon (nivel 16) |
| 379 | 5 | Charmeleon |  | Fuego | 58 | 64 | 58 | 80 | 65 | 80 | 405 | Mar Llamas | Poder Solar | 45 | Charizard (nivel 36) |
| 380 | 6 | Charizard |  | Fuego/Volador | 78 | 84 | 78 | 109 | 85 | 100 | 534 | Mar Llamas | Poder Solar | 45 |  |
| 381 | 772 | Código Cero |  | Normal | 95 | 95 | 95 | 95 | 95 | 59 | 534 | Armadura Batalla | Armadura Batalla | 3 | Silvally (nivel con amistad) |
| 382 | 773 | Silvally |  | Normal | 95 | 95 | 95 | 95 | 95 | 95 | 570 | Sistema Alfa | Sistema Alfa | 3 |  |
| 383 | 246 | Larvitar |  | Roca/Tierra | 50 | 64 | 50 | 45 | 50 | 41 | 300 | Agallas | Velo Arena | 45 | Pupitar (nivel 30) |
| 384 | 247 | Pupitar |  | Roca/Tierra | 70 | 84 | 70 | 65 | 70 | 51 | 410 | Mudar | Mudar | 45 | Tyranitar (nivel 55) |
| 385 | 248 | Tyranitar |  | Roca/Siniestro | 100 | 134 | 110 | 95 | 100 | 61 | 600 | Chorro Arena | Nerviosismo | 45 |  |
| 386 | 633 | Deino |  | Siniestro/Dragón | 52 | 65 | 50 | 45 | 50 | 38 | 300 | Entusiasmo | Entusiasmo | 45 | Zweilous (nivel 50) |
| 387 | 634 | Zweilous |  | Siniestro/Dragón | 72 | 85 | 70 | 65 | 70 | 58 | 420 | Entusiasmo | Entusiasmo | 45 | Hydreigon (nivel 64) |
| 388 | 635 | Hydreigon |  | Siniestro/Dragón | 92 | 105 | 90 | 125 | 90 | 98 | 600 | Levitación | Levitación | 45 |  |
| 389 | 704 | Goomy |  | Dragón | 45 | 50 | 35 | 55 | 75 | 40 | 300 | Herbívoro / Hidratación | Baba | 45 | Sliggoo (nivel 40) |
| 390 | 705 | Sliggoo |  | Dragón | 68 | 75 | 53 | 83 | 113 | 60 | 452 | Herbívoro / Hidratación | Baba | 45 | Goodra (nivel con lluvia 50) |
| 391 | 706 | Goodra |  | Dragón | 90 | 100 | 70 | 110 | 150 | 80 | 600 | Herbívoro / Hidratación | Baba | 45 |  |
| 392 | 782 | Jangmo-o |  | Dragón | 45 | 55 | 65 | 45 | 45 | 45 | 300 | Antibalas / Insonorizar | Funda | 45 | Hakamo-o (nivel 35) |
| 393 | 783 | Hakamo-o |  | Dragón/Lucha | 55 | 75 | 90 | 65 | 70 | 65 | 420 | Antibalas / Insonorizar | Funda | 45 | Kommo-o (nivel 45) |
| 394 | 784 | Kommo-o |  | Dragón/Lucha | 75 | 110 | 125 | 100 | 105 | 85 | 600 | Antibalas / Insonorizar | Funda | 45 |  |
| 395 | 885 | Dreepy |  | Dragón/Fantasma | 28 | 60 | 30 | 40 | 30 | 82 | 270 | Cuerpo Puro / Allanamiento | Cuerpo Maldito | 45 | Drakloak (nivel 50) |
| 396 | 886 | Drakloak |  | Dragón/Fantasma | 68 | 80 | 50 | 60 | 50 | 102 | 410 | Cuerpo Puro / Allanamiento | Cuerpo Maldito | 45 | Dragapult (nivel 60) |
| 397 | 887 | Dragapult |  | Dragón/Fantasma | 88 | 120 | 75 | 100 | 75 | 142 | 600 | Cuerpo Puro / Allanamiento | Cuerpo Maldito | 45 |  |
| 398 | 888 | Zacian |  | Hada | 92 | 130 | 115 | 80 | 115 | 138 | 670 | Espada Indómita | Espada Indómita | 10 |  |
| 399 | 889 | Zamazenta |  | Lucha | 92 | 130 | 115 | 80 | 115 | 138 | 670 | Escudo Recio | Escudo Recio | 10 |  |
| 400 | 890 | Eternatus |  | Veneno/Dragón | 140 | 85 | 95 | 145 | 95 | 130 | 690 | Presión | Presión | 255 |  |

## 4. Movimientos por nivel (Pokédex de Galar)

Nivel 0 = al evolucionar. Movimientos huevo detrás.

**001 Grookey**: 1 Arañazo, 1 Gruñido, 6 Punzada Rama, 8 Mofa, 12 Hoja Afilada, 17 Chirrido, 20 Desarme, 24 Atizar, 28 Alboroto, 32 Mazazo, 36 Esfuerzo · _Huevo_: Desarrollo, Machada, Sorpresa, Fuerza, Adaptación, Abatidoras, Drenadoras

**002 Thwackey**: 0 Doble Golpe, 1 Doble Golpe, 1 Arañazo, 1 Gruñido, 1 Punzada Rama, 1 Mofa, 12 Hoja Afilada, 19 Chirrido, 24 Desarme, 30 Atizar, 36 Alboroto, 42 Mazazo, 48 Esfuerzo

**003 Rillaboom**: 0 Batería Asalto, 1 Batería Asalto, 1 Doble Golpe, 1 Campo de Hierba, 1 Rugido de Guerra, 1 Arañazo, 1 Gruñido, 1 Punzada Rama, 1 Mofa, 12 Hoja Afilada, 19 Chirrido, 24 Desarme, 30 Atizar, 38 Alboroto, 46 Mazazo, 54 Esfuerzo, 62 Estruendo

**004 Scorbunny**: 1 Placaje, 1 Gruñido, 6 Ascuas, 8 Ataque Rápido, 12 Doble Patada, 17 Nitrocarga, 20 Agilidad, 24 Golpe Cabeza, 28 Contraataque, 32 Bote, 36 Doble Filo · _Huevo_: Pat. Salto Alta, Ataque Arena, Golpe Bajo, Superdiente

**005 Raboot**: 1 Placaje, 1 Gruñido, 1 Ascuas, 1 Ataque Rápido, 12 Doble Patada, 19 Nitrocarga, 24 Agilidad, 30 Golpe Cabeza, 36 Contraataque, 42 Bote, 48 Doble Filo

**006 Cinderace**: 0 Balón Ígneo, 1 Balón Ígneo, 1 Amago, 1 Placaje, 1 Gruñido, 1 Ascuas, 1 Ataque Rápido, 12 Doble Patada, 19 Nitrocarga, 24 Agilidad, 30 Golpe Cabeza, 38 Contraataque, 46 Bote, 54 Doble Filo, 62 Cambio de Cancha

**007 Sobble**: 1 Destructor, 1 Gruñido, 6 Pistola Agua, 8 Atadura, 12 Hidropulso, 17 Ojos Llorosos, 20 Golpe Bajo, 24 Ida y Vuelta, 28 Hidroariete, 32 Empapar, 36 Danza Lluvia · _Huevo_: Acua Jet, Doble Equipo, Acua Aro, Neblina, Niebla, Esquirla Helada, Aguijón Letal

**008 Drizzile**: 1 Destructor, 1 Gruñido, 1 Pistola Agua, 1 Atadura, 12 Hidropulso, 19 Ojos Llorosos, 24 Golpe Bajo, 30 Ida y Vuelta, 36 Hidroariete, 42 Empapar, 48 Danza Lluvia

**009 Inteleon**: 0 Disparo Certero, 1 Disparo Certero, 1 Acróbata, 1 Destructor, 1 Gruñido, 1 Pistola Agua, 1 Atadura, 12 Hidropulso, 19 Ojos Llorosos, 24 Golpe Bajo, 30 Ida y Vuelta, 38 Hidroariete, 46 Empapar, 54 Danza Lluvia, 62 Hidrobomba

**010 Blipbug**: 1 Estoicismo · _Huevo_: Acoso, Supersónico, Red Viscosa, Recuperación

**011 Dottler**: 0 Reflejo, 0 Pantalla de Luz, 0 Confusión, 1 Reflejo, 1 Pantalla de Luz, 1 Confusión, 1 Estoicismo

**012 Orbeetle**: 1 Reflejo, 1 Pantalla de Luz, 1 Confusión, 1 Estoicismo, 4 Rayo Confuso, 8 Capa Mágica, 12 Agilidad, 16 Psicorrayo, 20 Hipnosis, 24 Cambio de Banda, 28 Zumbido, 32 Manto Espejo, 36 Psíquico, 40 Cede Paso, 44 Paz Mental, 48 Campo Psíquico

**013 Caterpie**: 1 Placaje, 1 Disparo Demora, 9 Picadura

**014 Metapod**: 0 Fortaleza, 1 Fortaleza

**015 Butterfree**: 0 Tornado, 1 Tornado, 1 Fortaleza, 1 Placaje, 1 Disparo Demora, 1 Picadura, 4 Supersónico, 8 Confusión, 12 Polvo Veneno, 12 Paralizador, 12 Somnífero, 16 Psicorrayo, 20 Remolino, 24 Tajo Aéreo, 28 Velo Sagrado, 32 Zumbido, 36 Viento Afín, 40 Polvo Ira, 44 Danza Aleteo

**016 Grubbin**: 1 Agarre, 1 Bofetón Lodo, 5 Disparo Demora, 10 Picadura, 15 Mordisco, 21 Chispa, 25 Red Viscosa, 30 Tijera X, 35 Triturar, 40 Excavar · _Huevo_: Fortaleza, Chispazo

**017 Charjabug**: 0 Carga, 1 Carga, 1 Agarre, 1 Bofetón Lodo, 1 Disparo Demora, 1 Picadura, 15 Mordisco, 23 Chispa, 29 Red Viscosa, 36 Tijera X, 43 Triturar, 50 Excavar, 57 Defensa Férrea, 64 Chispazo

**018 Vikavolt**: 0 Rayo, 1 Rayo, 1 Carga, 1 Tijera X, 1 Triturar, 1 Excavar, 1 Defensa Férrea, 1 Chispazo, 1 Agarre, 1 Bofetón Lodo, 1 Disparo Demora, 1 Picadura, 15 Mordisco, 23 Chispa, 29 Red Viscosa, 36 Zumbido, 43 Guillotina, 50 Vuelo, 57 Agilidad, 64 Electrocañón

**019 Hoothoot**: 1 Picotazo, 1 Gruñido, 3 Placaje, 6 Eco Voz, 9 Confusión, 12 Reflejo, 15 Psicocambio, 18 Tajo Aéreo, 21 Paranormal, 24 Derribo, 27 Alboroto, 30 Respiro, 33 Fuerza Lunar, 36 Hipnosis, 39 Comesueños · _Huevo_: Supersónico, Ataque Ala, Remolino, Danza Pluma, Tinieblas, Despejar

**020 Noctowl**: 1 Ataque Aéreo, 1 Picotazo, 1 Gruñido, 1 Placaje, 1 Eco Voz, 9 Confusión, 12 Reflejo, 15 Psicocambio, 18 Tajo Aéreo, 23 Paranormal, 28 Derribo, 33 Alboroto, 38 Respiro, 43 Fuerza Lunar, 48 Hipnosis, 53 Comesueños

**021 Rookidee**: 1 Picotazo, 1 Malicioso, 4 Chulería, 8 Afilagarras, 12 Ataque Furia, 16 Picoteo, 20 Mofa, 24 Cara Susto, 28 Pico Taladro, 32 Contoneo, 36 Pájaro Osado · _Huevo_: Ataque Aéreo, Ataque Arena, Viento Afín, Despejar, Golpe Roca, Rencor, Respiro

**022 Corvisquire**: 1 Picotazo, 1 Malicioso, 1 Chulería, 1 Afilagarras, 12 Ataque Furia, 16 Picoteo, 22 Mofa, 28 Cara Susto, 34 Pico Taladro, 40 Contoneo, 46 Pájaro Osado

**023 Corviknight**: 0 Ala de Acero, 1 Ala de Acero, 1 Defensa Férrea, 1 Eco Metálico, 1 Picotazo, 1 Malicioso, 1 Chulería, 1 Afilagarras, 12 Ataque Furia, 16 Picoteo, 22 Mofa, 28 Cara Susto, 34 Pico Taladro, 42 Contoneo, 50 Pájaro Osado

**024 Skwovet**: 1 Placaje, 1 Agitacola, 5 Mordisco, 10 Atiborramiento, 15 Reserva, 15 Tragar, 15 Escupir, 20 Golpe Cuerpo, 25 Descanso, 30 Contraataque, 35 Semilladora, 40 Superdiente, 45 Eructo · _Huevo_: Rodar, Rizo Defensa, Última Baza, Tambor

**025 Greedent**: 0 Antojo, 1 Antojo, 1 Placaje, 1 Agitacola, 1 Mordisco, 1 Atiborramiento, 15 Reserva, 15 Tragar, 15 Escupir, 20 Golpe Cuerpo, 27 Descanso, 34 Contraataque, 41 Semilladora, 48 Superdiente, 55 Eructo

**026 Pidove**: 1 Tornado, 1 Gruñido, 4 Malicioso, 8 Ataque Rápido, 12 Mofa, 16 Aire Afilado, 20 Contoneo, 24 Danza Pluma, 28 Detección, 32 Tajo Aéreo, 36 Respiro, 40 Viento Afín, 44 Ataque Aéreo · _Huevo_: Hipnosis, Deseo, Sol Matinal, Tajo Umbrío, Despejar

**027 Tranquill**: 1 Tornado, 1 Gruñido, 1 Malicioso, 1 Ataque Rápido, 12 Mofa, 16 Aire Afilado, 20 Contoneo, 26 Danza Pluma, 34 Detección, 38 Tajo Aéreo, 44 Respiro, 50 Viento Afín, 56 Ataque Aéreo

**028 Unfezant**: 1 Tornado, 1 Gruñido, 1 Malicioso, 1 Ataque Rápido, 12 Mofa, 16 Aire Afilado, 20 Contoneo, 26 Danza Pluma, 36 Detección, 42 Tajo Aéreo, 50 Respiro, 58 Viento Afín, 66 Ataque Aéreo

**029 Nickit**: 1 Ataque Rápido, 1 Agitacola, 4 Paliza, 8 Afilagarras, 12 Alarido, 16 Buena Baza, 20 Maquinación, 24 Golpe Bajo, 28 Tajo Umbrío, 32 Plumerazo, 36 Juego Sucio · _Huevo_: Anticipo, Desarme, Aullido, Tormento

**030 Thievul**: 0 Ladrón, 1 Ladrón, 1 Ataque Rápido, 1 Agitacola, 1 Paliza, 1 Afilagarras, 12 Alarido, 16 Buena Baza, 22 Maquinación, 28 Golpe Bajo, 34 Tajo Umbrío, 40 Plumerazo, 46 Juego Sucio, 52 Última Palabra

**031 Zigzagoon**: 1 Placaje, 1 Gruñido, 3 Ataque Arena, 6 Agitacola, 9 Antojo, 12 Golpe Cabeza, 15 Ojitos Tiernos, 18 Pin Misil, 21 Descanso, 24 Derribo, 27 Lanzamiento, 30 Azote, 33 Tambor, 36 Doble Filo · _Huevo_: Cosquillas, Onda Simple, Veloc. Extrema

**031 Zigzagoon (forma 1)**: 1 Placaje, 1 Malicioso, 3 Ataque Arena, 6 Lengüetazo, 9 Alarido, 12 Golpe Cabeza, 15 Ojitos Tiernos, 18 Pin Misil, 21 Descanso, 24 Derribo, 27 Cara Susto, 30 Contraataque, 33 Mofa, 36 Doble Filo · _Huevo_: Última Palabra, Anticipo, Desarme

**032 Linoone**: 0 Cuchillada, 1 Cuchillada, 1 Trapicheo, 1 Pin Misil, 1 Ojitos Tiernos, 1 Placaje, 1 Gruñido, 1 Ataque Arena, 1 Agitacola, 9 Antojo, 12 Golpe Cabeza, 15 Afilagarras, 18 Golpes Furia, 23 Descanso, 28 Derribo, 33 Lanzamiento, 38 Azote, 43 Tambor, 48 Doble Filo

**032 Linoone (forma 1)**: 0 Tajo Umbrío, 1 Tajo Umbrío, 1 Trapicheo, 1 Pin Misil, 1 Ojitos Tiernos, 1 Placaje, 1 Malicioso, 1 Ataque Arena, 1 Lengüetazo, 9 Alarido, 12 Golpe Cabeza, 15 Afilagarras, 18 Golpes Furia, 23 Descanso, 28 Derribo, 33 Cara Susto, 38 Contraataque, 43 Mofa, 48 Doble Filo

**033 Obstagoon**: 0 Obstrucción, 1 Obstrucción, 1 Tajo Cruzado, 1 Sumisión, 1 Tajo Umbrío, 1 Trapicheo, 1 Pin Misil, 1 Ojitos Tiernos, 1 Placaje, 1 Malicioso, 1 Ataque Arena, 1 Lengüetazo, 9 Alarido, 12 Golpe Cabeza, 15 Afilagarras, 18 Golpes Furia, 23 Descanso, 28 Derribo, 35 Cara Susto, 42 Contraataque, 49 Mofa, 56 Doble Filo

**034 Wooloo**: 1 Placaje, 1 Gruñido, 4 Rizo Defensa, 8 Copión, 12 Isoguardia, 16 Doble Patada, 21 Golpe Cabeza, 25 Derribo, 28 Cambiadefensa, 32 Inversión, 36 Rizo Algodón, 40 Doble Filo · _Huevo_: Pisotón, Contoneo, Contraataque

**035 Dubwool**: 1 Placaje, 1 Gruñido, 1 Rizo Defensa, 1 Copión, 12 Isoguardia, 16 Doble Patada, 21 Golpe Cabeza, 27 Derribo, 32 Cambiadefensa, 38 Inversión, 44 Rizo Algodón, 50 Doble Filo, 56 Última Baza

**036 Lotad**: 1 Impresionar, 1 Gruñido, 3 Absorber, 6 Pistola Agua, 9 Neblina, 12 Megaagotar, 16 Azote, 20 Rayo Burbuja, 24 Adaptación, 28 Gigadrenado, 33 Danza Lluvia, 38 Cabezazo Zen, 43 Energibola · _Huevo_: Fotosíntesis, Hoja Afilada, Dulce Aroma, Drenadoras, Cosquillas, Contraataque, Danza Caos

**037 Lombre**: 1 Danza Caos, 1 Sorpresa, 1 Desarme, 1 Azote, 1 Impresionar, 1 Gruñido, 1 Absorber, 1 Pistola Agua, 9 Neblina, 12 Megaagotar, 18 Golpes Furia, 24 Rayo Burbuja, 30 Adaptación, 36 Gigadrenado, 43 Danza Lluvia, 50 Cabezazo Zen, 57 Energibola, 64 Hidrobomba

**038 Ludicolo**: 1 Danza Caos, 1 Sorpresa, 1 Desarme, 1 Azote, 1 Neblina, 1 Megaagotar, 1 Golpes Furia, 1 Rayo Burbuja, 1 Adaptación, 1 Gigadrenado, 1 Danza Lluvia, 1 Cabezazo Zen, 1 Energibola, 1 Hidrobomba, 1 Impresionar, 1 Gruñido, 1 Absorber, 1 Pistola Agua

**039 Seedot**: 1 Placaje, 1 Fortaleza, 3 Absorber, 6 Impresionar, 9 Desarrollo, 12 Rodar, 15 Megaagotar, 18 Vendetta, 21 Adaptación, 24 Día Soleado, 27 Fotosíntesis, 30 Golpe Bajo, 33 Explosión · _Huevo_: Drenadoras, Ataque Rápido, Derribo, Abatidoras, Despejar, Tajo Umbrío

**040 Nuzleaf**: 0 Hoja Afilada, 1 Hoja Afilada, 1 Aire Afilado, 1 Tormento, 1 Sorpresa, 1 Contoneo, 1 Fotosíntesis, 1 Explosión, 1 Placaje, 1 Fortaleza, 1 Absorber, 1 Impresionar, 9 Desarrollo, 12 Rodar, 18 Megaagotar, 24 Vendetta, 30 Adaptación, 36 Día Soleado, 43 Paranormal, 50 Golpe Bajo, 57 Hoja Aguda

**041 Shiftry**: 0 Ciclón de Hojas, 1 Ciclón de Hojas, 1 Hoja Afilada, 1 Aire Afilado, 1 Tormento, 1 Sorpresa, 1 Contoneo, 1 Remolino, 1 Vendaval, 1 Fotosíntesis, 1 Explosión, 1 Desarrollo, 1 Rodar, 1 Megaagotar, 1 Vendetta, 1 Adaptación, 1 Día Soleado, 1 Paranormal, 1 Golpe Bajo, 1 Hoja Aguda, 1 Placaje, 1 Fortaleza, 1 Absorber, 1 Impresionar

**042 Chewtle**: 1 Placaje, 1 Pistola Agua, 7 Mordisco, 14 Protección, 21 Golpe Cabeza, 28 Contraataque, 35 Presa Maxilar, 42 Hidroariete, 49 Golpe Cuerpo · _Huevo_: Cabezazo, Bilis, Cola Dragón

**043 Drednaw**: 0 Tumba Rocas, 1 Tumba Rocas, 1 Concha Filo, 1 Triturar, 1 Pulimento, 1 Placaje, 1 Pistola Agua, 1 Mordisco, 1 Protección, 21 Golpe Cabeza, 30 Contraataque, 39 Presa Maxilar, 48 Hidroariete, 57 Golpe Cuerpo, 66 Testarazo

**044 Purrloin**: 1 Arañazo, 1 Gruñido, 4 Ataque Arena, 5 Sorpresa, 12 Golpes Furia, 16 Tormento, 21 Buena Baza, 24 Afilagarras, 28 Golpe Bajo, 32 Maquinación, 36 Tajo Umbrío, 40 Carantoña · _Huevo_: Bostezo, Antojo, Copión, Cuchillada, Doble Equipo, Ataque Rápido

**045 Liepard**: 1 Arañazo, 1 Gruñido, 1 Ataque Arena, 1 Sorpresa, 12 Golpes Furia, 16 Tormento, 23 Buena Baza, 28 Afilagarras, 34 Golpe Bajo, 40 Maquinación, 46 Tajo Umbrío, 52 Carantoña

**046 Yamper**: 1 Placaje, 1 Agitacola, 5 Moflete Estático, 10 Mordisco, 15 Rugido, 20 Chispa, 26 Encanto, 30 Triturar, 35 Carga, 40 Voltio Cruel, 45 Carantoña · _Huevo_: Doble Filo, Ataque Arena, Nitrocarga, Chispazo, Aullido

**047 Boltund**: 1 Electrificación, 1 Placaje, 1 Agitacola, 1 Moflete Estático, 1 Mordisco, 15 Rugido, 20 Chispa, 28 Encanto, 34 Triturar, 41 Carga, 48 Voltio Cruel, 55 Carantoña, 62 Campo Eléctrico

**048 Bunnelby**: 1 Bofetón Lodo, 1 Malicioso, 3 Placaje, 6 Aguzar, 9 Ataque Rápido, 12 Disparo Lodo, 15 Azote, 18 Doble Patada, 21 Terratemblor, 24 Excavar, 27 Bote, 30 Derribo, 33 Danza Espada, 36 Terremoto, 39 Superdiente · _Huevo_: Rizo Defensa, Rodar

**049 Diggersby**: 1 Bofetón Lodo, 1 Malicioso, 1 Placaje, 1 Aguzar, 9 Ataque Rápido, 12 Disparo Lodo, 15 Azote, 18 Doble Patada, 23 Terratemblor, 28 Excavar, 33 Bote, 38 Derribo, 43 Danza Espada, 48 Terremoto, 53 Superdiente, 58 Machada

**050 Minccino**: 1 Destructor, 1 Ojitos Tiernos, 4 Refuerzo, 8 Eco Voz, 12 Canto, 16 Encanto, 20 Meteoros, 24 Otra Vez, 28 Cede Paso, 32 Plumerazo, 36 Cosquillas, 40 Atizar, 44 Vozarrón, 48 Última Baza · _Huevo_: Agitacola, Acua Cola, Desarme, Azote

**051 Cinccino**: 1 Semilladora, 1 Pedrada, 1 Canto, 1 Encanto, 1 Meteoros, 1 Otra Vez, 1 Cede Paso, 1 Plumerazo, 1 Cosquillas, 1 Atizar, 1 Vozarrón, 1 Última Baza, 1 Destructor, 1 Ojitos Tiernos, 1 Refuerzo, 1 Eco Voz

**052 Bounsweet**: 1 Salpicadura, 4 Camaradería, 8 Giro Rápido, 12 Hoja Afilada, 16 Dulce Aroma, 20 Hoja Mágica, 24 Azote, 28 Danza Caos, 32 Niebla Aromática, 36 Aromaterapia · _Huevo_: Fotosíntesis, Acupresión, Esfuerzo

**053 Steenee**: 1 Azote, 1 Salpicadura, 1 Camaradería, 1 Giro Rápido, 1 Hoja Afilada, 16 Dulce Aroma, 22 Hoja Mágica, 28 Pisotón, 34 Danza Caos, 40 Niebla Aromática, 46 Aromaterapia, 52 Lluevehojas

**054 Tsareena**: 0 Patada Tropical, 1 Patada Tropical, 1 Latigazo, 1 Azote, 1 Camaradería, 1 Salpicadura, 1 Contoneo, 1 Giro Rápido, 1 Hoja Afilada, 16 Dulce Aroma, 22 Hoja Mágica, 28 Pisotón, 34 Danza Caos, 40 Niebla Aromática, 46 Aromaterapia, 52 Lluevehojas, 58 Pat. Salto Alta

**055 Oddish**: 1 Absorber, 1 Desarrollo, 4 Ácido, 8 Dulce Aroma, 12 Megaagotar, 14 Polvo Veneno, 16 Paralizador, 18 Somnífero, 20 Gigadrenado, 24 Tóxico, 28 Fuerza Lunar, 32 Campo de Hierba, 36 Luz Lunar, 40 Danza Pétalo · _Huevo_: Hoja Afilada, Azote, Fotosíntesis, Arraigo, Cosquillas, Danza Caos, Adaptación, Cede Paso, Absorbefuerza, Drenadoras

**056 Gloom**: 1 Absorber, 1 Desarrollo, 1 Ácido, 1 Dulce Aroma, 12 Megaagotar, 14 Polvo Veneno, 16 Paralizador, 18 Somnífero, 20 Gigadrenado, 26 Tóxico, 32 Fuerza Lunar, 38 Campo de Hierba, 44 Luz Lunar, 50 Danza Pétalo

**057 Vileplume**: 0 Tormenta Floral, 1 Tormenta Floral, 1 Aromaterapia, 1 Megaagotar, 1 Polvo Veneno, 1 Paralizador, 1 Somnífero, 1 Gigadrenado, 1 Tóxico, 1 Fuerza Lunar, 1 Campo de Hierba, 1 Luz Lunar, 1 Danza Pétalo, 1 Absorber, 1 Desarrollo, 1 Ácido, 1 Dulce Aroma

**058 Bellossom**: 0 Tormenta Floral, 1 Tormenta Floral, 1 Danza Aleteo, 1 Megaagotar, 1 Polvo Veneno, 1 Paralizador, 1 Somnífero, 1 Gigadrenado, 1 Tóxico, 1 Fuerza Lunar, 1 Campo de Hierba, 1 Luz Lunar, 1 Danza Pétalo, 1 Absorber, 1 Desarrollo, 1 Ácido, 1 Dulce Aroma

**059 Budew**: 1 Absorber, 1 Desarrollo, 1 Paralizador, 1 Abatidoras · _Huevo_: Fotosíntesis, Esporagodón, Somnífero, Hoja Afilada, Paranormal, Gota Vital

**060 Roselia**: 0 Picotazo Veneno, 1 Picotazo Veneno, 1 Absorber, 1 Desarrollo, 1 Paralizador, 1 Abatidoras, 5 Megaagotar, 10 Drenadoras, 15 Hoja Mágica, 20 Púas Tóxicas, 25 Dulce Aroma, 30 Gigadrenado, 35 Fotosíntesis, 40 Tóxico, 45 Tormenta Floral, 50 Aromaterapia, 55 Arraigo, 60 Danza Pétalo · _Huevo_: Esporagodón, Somnífero, Hoja Afilada, Paranormal, Gota Vital

**061 Roserade**: 1 Campo de Hierba, 1 Picotazo Veneno, 1 Trampa Venenosa, 1 Megaagotar, 1 Drenadoras, 1 Hoja Mágica, 1 Púas Tóxicas, 1 Dulce Aroma, 1 Gigadrenado, 1 Fotosíntesis, 1 Tóxico, 1 Tormenta Floral, 1 Aromaterapia, 1 Arraigo, 1 Danza Pétalo, 1 Absorber, 1 Desarrollo, 1 Paralizador, 1 Abatidoras

**062 Wingull**: 1 Gruñido, 1 Pistola Agua, 5 Ataque Rápido, 10 Supersónico, 15 Ataque Ala, 20 Hidropulso, 26 Agilidad, 30 Tajo Aéreo, 35 Neblina, 40 Respiro, 45 Vendaval · _Huevo_: Ciclón, Tornado, Acua Aro, Desarme, Empapar, Vasta Guardia, Aire Afilado, Golpe Aéreo

**063 Pelipper**: 1 Protección, 1 Empapar, 1 Ataque Rápido, 1 Agilidad, 1 Tajo Aéreo, 1 Gruñido, 1 Pistola Agua, 1 Viento Afín, 1 Supersónico, 15 Ataque Ala, 20 Hidropulso, 28 Reserva, 28 Tragar, 28 Escupir, 34 Lanzamiento, 41 Neblina, 48 Respiro, 55 Vendaval, 62 Hidrobomba

**064 Joltik**: 1 Absorber, 1 Corte Furia, 4 Electrotela, 8 Picadura, 12 Disparo Demora, 16 Onda Trueno, 20 Bola Voltio, 24 Agilidad, 28 Golpe Bajo, 32 Cuchillada, 37 Chispazo, 40 Chirrido, 44 Bilis, 48 Zumbido · _Huevo_: Picotazo Veneno, Plancha, Estoicismo, Doble Equipo, Acoso

**065 Galvantula**: 0 Red Viscosa, 1 Red Viscosa, 1 Absorber, 1 Corte Furia, 1 Electrotela, 1 Picadura, 12 Disparo Demora, 16 Onda Trueno, 20 Bola Voltio, 24 Agilidad, 28 Golpe Bajo, 32 Cuchillada, 39 Chispazo, 44 Chirrido, 50 Bilis, 56 Zumbido

**066 Electrike**: 1 Placaje, 1 Onda Trueno, 4 Malicioso, 8 Aullido, 12 Ataque Rápido, 16 Onda Voltio, 20 Mordisco, 24 Colmillo Rayo, 28 Rugido, 32 Chispazo, 36 Carga, 40 Voltio Cruel, 44 Trueno · _Huevo_: Golpe Cabeza, Maldición, Trapicheo, Chispa

**067 Manectric**: 1 Colmillo Ígneo, 1 Placaje, 1 Onda Trueno, 1 Malicioso, 1 Aullido, 12 Ataque Rápido, 16 Onda Voltio, 20 Mordisco, 24 Colmillo Rayo, 30 Rugido, 36 Chispazo, 42 Carga, 48 Voltio Cruel, 54 Trueno, 60 Campo Eléctrico

**068 Vulpix**: 1 Ascuas, 1 Agitacola, 4 Anulación, 8 Ataque Rápido, 12 Rencor, 16 Calcinación, 20 Rayo Confuso, 24 Fuego Fatuo, 28 Paranormal, 32 Lanzallamas, 36 Sellar, 40 Giro Fuego, 44 Velo Sagrado, 48 Infierno, 52 Rabia, 56 Llamarada · _Huevo_: Hipnosis, Azote, Aullido, Legado, Ojitos Tiernos, Rugido, Nitrocarga

**068 Vulpix (forma 1)**: 1 Nieve Polvo, 1 Agitacola, 4 Anulación, 8 Esquirla Helada, 12 Rencor, 16 Viento Hielo, 20 Rayo Confuso, 24 Rayo Aurora, 28 Paranormal, 32 Rayo Hielo, 36 Sellar, 40 Neblina, 44 Velo Aurora, 48 Frío Polar, 52 Rabia, 56 Ventisca · _Huevo_: Liofilización, Hipnosis, Azote, Aullido, Fuerza Lunar, Ojitos Tiernos, Rugido

**069 Ninetales**: 1 Maquinación, 1 Calcinación, 1 Rencor, 1 Calcinación, 1 Rayo Confuso, 1 Fuego Fatuo, 1 Paranormal, 1 Lanzallamas, 1 Sellar, 1 Giro Fuego, 1 Velo Sagrado, 1 Infierno, 1 Rabia, 1 Llamarada, 1 Ascuas, 1 Agitacola, 1 Anulación, 1 Ataque Rápido

**069 Ninetales (forma 1)**: 0 Brillo Mágico, 1 Brillo Mágico, 1 Maquinación, 1 Rencor, 1 Viento Hielo, 1 Rayo Confuso, 1 Rayo Aurora, 1 Paranormal, 1 Rayo Hielo, 1 Sellar, 1 Neblina, 1 Velo Aurora, 1 Frío Polar, 1 Rabia, 1 Ventisca, 1 Nieve Polvo, 1 Agitacola, 1 Anulación, 1 Esquirla Helada

**070 Growlithe**: 1 Ascuas, 1 Malicioso, 4 Aullido, 8 Mordisco, 12 Rueda Fuego, 16 Refuerzo, 20 Agilidad, 24 Colmillo Ígneo, 28 Represalia, 32 Triturar, 36 Derribo, 40 Lanzallamas, 44 Rugido, 48 Carantoña, 52 Inversión, 56 Envite Ígneo · _Huevo_: Saña, Doble Filo, Sol Matinal, Antojo, Doble Patada

**071 Arcanine**: 0 Veloc. Extrema, 1 Veloc. Extrema, 1 Llama Final, 1 Rueda Fuego, 1 Refuerzo, 1 Agilidad, 1 Colmillo Ígneo, 1 Represalia, 1 Triturar, 1 Derribo, 1 Lanzallamas, 1 Rugido, 1 Carantoña, 1 Inversión, 1 Envite Ígneo, 1 Ascuas, 1 Malicioso, 1 Aullido, 1 Mordisco

**072 Vanillite**: 1 Impresionar, 1 Fortaleza, 4 Mofa, 8 Neblina, 12 Viento Hielo, 16 Alud, 20 Granizo, 24 Carámbano, 28 Alboroto, 32 Armadura Ácida, 36 Manto Espejo, 40 Rayo Hielo, 44 Ventisca, 48 Frío Polar · _Huevo_: Aligerar, Levitón, Esquirla Helada, Explosión, Velo Aurora, Chuzos

**073 Vanillish**: 1 Impresionar, 1 Fortaleza, 1 Mofa, 1 Neblina, 12 Viento Hielo, 16 Alud, 20 Granizo, 24 Carámbano, 28 Alboroto, 32 Armadura Ácida, 38 Manto Espejo, 44 Rayo Hielo, 50 Ventisca, 56 Frío Polar

**074 Vanilluxe**: 1 Meteorobola, 1 Chuzos, 1 Liofilización, 1 Impresionar, 1 Fortaleza, 1 Mofa, 1 Neblina, 12 Viento Hielo, 16 Alud, 20 Granizo, 24 Carámbano, 28 Alboroto, 32 Armadura Ácida, 38 Manto Espejo, 44 Rayo Hielo, 52 Ventisca, 60 Frío Polar

**075 Swinub**: 1 Placaje, 1 Bofetón Lodo, 5 Nieve Polvo, 10 Azote, 15 Esquirla Helada, 20 Neblina, 25 Aguante, 30 Viento Hielo, 35 Amnesia, 40 Derribo, 45 Terremoto, 50 Ventisca · _Huevo_: Mordisco, Poder Pasado, Doble Filo, Fisura, Maldición, Chuzos, Liofilización

**076 Piloswine**: 0 Colmillo Hielo, 1 Colmillo Hielo, 1 Poder Pasado, 1 Placaje, 1 Bofetón Lodo, 1 Nieve Polvo, 1 Azote, 15 Esquirla Helada, 20 Neblina, 25 Aguante, 30 Viento Hielo, 37 Amnesia, 44 Derribo, 51 Terremoto, 58 Ventisca, 65 Saña

**077 Mamoswine**: 0 Doble Golpe, 1 Doble Golpe, 1 Colmillo Hielo, 1 Poder Pasado, 1 Placaje, 1 Bofetón Lodo, 1 Nieve Polvo, 1 Azote, 15 Esquirla Helada, 20 Neblina, 25 Aguante, 30 Viento Hielo, 37 Amnesia, 44 Derribo, 51 Terremoto, 58 Ventisca, 65 Saña

**078 Delibird**: 1 Presente, 25 Pico Taladro · _Huevo_: Rayo Aurora, Ataque Rápido, Salpicadura, Giro Rápido, Esquirla Helada, Sorpresa, Liofilización, Mismo Destino, Contraataque, Velo Aurora, Legado

**079 Snorunt**: 1 Nieve Polvo, 1 Impresionar, 5 Malicioso, 10 Doble Equipo, 15 Esquirla Helada, 20 Protección, 25 Viento Hielo, 30 Vaho Gélido, 35 Mordisco, 40 Colmillo Hielo, 45 Granizo, 50 Golpe Cabeza, 55 Triturar, 60 Ventisca · _Huevo_: Bloqueo, Anulación, Trapicheo, Rodar, Chuzos

**080 Glalie**: 0 Liofilización, 1 Liofilización, 1 Frío Polar, 1 Nieve Polvo, 1 Impresionar, 1 Malicioso, 1 Doble Equipo, 15 Esquirla Helada, 20 Protección, 25 Viento Hielo, 30 Vaho Gélido, 35 Mordisco, 40 Colmillo Hielo, 47 Granizo, 54 Golpe Cabeza, 61 Triturar, 68 Ventisca

**081 Froslass**: 0 Infortunio, 1 Infortunio, 1 Mismo Destino, 1 Protección, 1 Mordisco, 1 Colmillo Hielo, 1 Golpe Cabeza, 1 Triturar, 1 Nieve Polvo, 1 Impresionar, 1 Malicioso, 1 Doble Equipo, 15 Esquirla Helada, 20 Beso Drenaje, 25 Viento Hielo, 30 Vaho Gélido, 35 Rayo Confuso, 40 Granizo, 47 Fuego Fatuo, 54 Velo Aurora, 61 Bola Sombra, 68 Ventisca

**082 Baltoy**: 1 Fortaleza, 1 Bofetón Lodo, 3 Giro Rápido, 6 Confusión, 9 Tumba Rocas, 12 Truco Fuerza, 15 Psicorrayo, 18 Poder Pasado, 21 Sellar, 24 Masa Cósmica, 27 Paranormal, 30 Tierra Viva, 33 Autodestrucción, 36 Isoguardia, 36 Isofuerza, 39 Tormenta Arena, 42 Explosión

**083 Claydol**: 0 Hiperrayo, 1 Hiperrayo, 1 Teletransporte, 1 Fortaleza, 1 Bofetón Lodo, 1 Giro Rápido, 1 Confusión, 9 Tumba Rocas, 12 Truco Fuerza, 15 Psicorrayo, 18 Poder Pasado, 21 Sellar, 24 Masa Cósmica, 27 Paranormal, 30 Tierra Viva, 33 Autodestrucción, 38 Isoguardia, 38 Isofuerza, 43 Tormenta Arena, 48 Explosión

**084 Mudbray**: 1 Bofetón Lodo, 1 Golpe Roca, 4 Defensa Férrea, 8 Doble Patada, 12 Terratemblor, 16 Pisotón, 20 Fuerza, 24 Contraataque, 28 Fuerza Equina, 32 Cuerpo Pesado, 36 Terremoto, 40 Megapatada, 44 Fuerza Bruta · _Huevo_: Doble Filo, Fisura, Antiaéreo, Rugido

**085 Mudsdale**: 1 Bofetón Lodo, 1 Golpe Roca, 1 Defensa Férrea, 1 Doble Patada, 12 Terratemblor, 16 Pisotón, 20 Fuerza, 24 Contraataque, 28 Fuerza Equina, 34 Cuerpo Pesado, 40 Terremoto, 46 Megapatada, 52 Fuerza Bruta

**086 Dwebble**: 1 Corte Furia, 1 Ataque Arena, 4 Refugio, 8 Antiaéreo, 12 Picadura, 16 Azote, 20 Cuchillada, 24 Avalancha, 28 Trampa Rocas, 32 Pedrada, 36 Tijera X, 40 Pulimento, 44 Rompecoraza, 48 Romperrocas · _Huevo_: Tajo Umbrío, Contraataque, Maldición, Bloqueo, Vasta Guardia, Desarme

**087 Crustle**: 1 Corte Furia, 1 Ataque Arena, 1 Refugio, 1 Antiaéreo, 12 Picadura, 16 Azote, 20 Cuchillada, 24 Avalancha, 28 Trampa Rocas, 32 Pedrada, 38 Tijera X, 44 Pulimento, 50 Rompecoraza, 56 Romperrocas

**088 Golett**: 1 Bofetón Lodo, 1 Impresionar, 4 Rizo Defensa, 8 Destructor, 12 Puño Sombra, 16 Maldición, 20 Tinieblas, 24 Pataleta, 28 Defensa Férrea, 32 Megapuño, 36 Bola Sombra, 40 Cuerpo Pesado, 44 Golpe Fantasma, 48 Machada, 52 Terremoto, 56 Puño Dinámico

**089 Golurk**: 1 Fuerza Equina, 1 Puño Certero, 1 Bofetón Lodo, 1 Impresionar, 1 Rizo Defensa, 1 Destructor, 12 Puño Sombra, 16 Maldición, 20 Tinieblas, 24 Pataleta, 28 Defensa Férrea, 32 Megapuño, 36 Bola Sombra, 40 Cuerpo Pesado, 46 Golpe Fantasma, 52 Machada, 58 Terremoto, 64 Puño Dinámico

**090 Munna**: 1 Poder Reserva, 1 Rizo Defensa, 4 Hipnosis, 8 Psicorrayo, 12 Sellar, 16 Luz Lunar, 20 Capa Mágica, 24 Cabezazo Zen, 28 Paz Mental, 32 Bostezo, 36 Psíquico, 40 Fuerza Lunar, 44 Comesueños, 48 Premonición, 52 Zona Extraña · _Huevo_: Maldición, Deseo Cura

**091 Musharna**: 1 Campo Psíquico, 1 Sellar, 1 Luz Lunar, 1 Capa Mágica, 1 Cabezazo Zen, 1 Paz Mental, 1 Bostezo, 1 Psíquico, 1 Fuerza Lunar, 1 Comesueños, 1 Premonición, 1 Zona Extraña, 1 Poder Reserva, 1 Rizo Defensa, 1 Hipnosis, 1 Psicorrayo

**092 Natu**: 1 Picotazo, 1 Malicioso, 5 Poder Reserva, 10 Teletransporte, 15 Rayo Confuso, 20 Tinieblas, 26 Psicocambio, 30 Cambiafuerza, 35 Cambiadefensa, 35 Psíquico, 40 Deseo, 45 Premonición · _Huevo_: Pico Taladro, Ataque Rápido, Danza Pluma, Golpe Bajo, Respiro, Onda Simple

**093 Xatu**: 0 Tajo Aéreo, 1 Tajo Aéreo, 1 Viento Afín, 1 Picotazo, 1 Malicioso, 1 Poder Reserva, 1 Teletransporte, 15 Rayo Confuso, 20 Tinieblas, 28 Psicocambio, 34 Cambiafuerza, 34 Cambiadefensa, 41 Psíquico, 48 Deseo, 55 Premonición

**094 Stufful**: 1 Placaje, 1 Malicioso, 4 Ojitos Tiernos, 8 Vendetta, 12 Giro Vil, 16 Aguante, 20 Fuerza, 24 Derribo, 28 Azote, 32 Machada, 36 Saña, 40 Divide Dolor, 44 Doble Filo, 48 Fuerza Bruta · _Huevo_: Palmeo, Rodar, Rizo Defensa, Pisotón

**095 Bewear**: 0 Atadura, 1 Atadura, 1 Placaje, 1 Malicioso, 1 Ojitos Tiernos, 1 Vendetta, 12 Giro Vil, 16 Aguante, 20 Fuerza, 24 Derribo, 30 Azote, 36 Machada, 42 Saña, 48 Divide Dolor, 54 Doble Filo, 60 Fuerza Bruta

**096 Snover**: 1 Nieve Polvo, 1 Malicioso, 5 Follaje, 10 Neblina, 15 Esquirla Helada, 20 Hoja Afilada, 25 Viento Hielo, 30 Contoneo, 35 Arraigo, 41 Mazazo, 45 Ventisca, 50 Frío Polar · _Huevo_: Drenadoras, Desarrollo, Doble Filo, Pisotón, Cabezazo

**097 Abomasnow**: 0 Puño Hielo, 1 Puño Hielo, 1 Velo Aurora, 1 Nieve Polvo, 1 Malicioso, 1 Follaje, 1 Neblina, 15 Esquirla Helada, 20 Hoja Afilada, 25 Viento Hielo, 30 Contoneo, 35 Arraigo, 43 Mazazo, 49 Ventisca, 56 Frío Polar

**098 Krabby**: 1 Pistola Agua, 1 Malicioso, 4 Fortaleza, 8 Garra Metal, 12 Disparo Lodo, 16 Protección, 20 Rayo Burbuja, 24 Pisotón, 29 Azote, 32 Concha Filo, 36 Atizar, 40 Danza Espada, 44 Martillazo, 48 Guillotina · _Huevo_: Desarme, Poder Pasado, Machada, Cuchillada, Tajo Umbrío

**099 Kingler**: 1 Vasta Guardia, 1 Machada, 1 Pistola Agua, 1 Malicioso, 1 Fortaleza, 1 Garra Metal, 12 Disparo Lodo, 16 Protección, 20 Rayo Burbuja, 24 Pisotón, 31 Azote, 36 Concha Filo, 42 Atizar, 48 Danza Espada, 54 Martillazo, 60 Guillotina

**100 Wooper**: 1 Pistola Agua, 1 Agitacola, 4 Danza Lluvia, 8 Disparo Lodo, 12 Neblina, 12 Niebla, 16 Atizar, 21 Bostezo, 24 Acua Cola, 28 Agua Lodosa, 32 Amnesia, 36 Tóxico, 40 Terremoto · _Huevo_: Poder Pasado, Maldición, Reserva, Tragar, Escupir, Contraataque, Doble Patada, Recuperación, Cede Paso, Bomba Ácida, Puño Incremento

**101 Quagsire**: 1 Pistola Agua, 1 Agitacola, 1 Danza Lluvia, 1 Disparo Lodo, 12 Neblina, 12 Niebla, 16 Atizar, 23 Bostezo, 28 Acua Cola, 34 Agua Lodosa, 40 Amnesia, 46 Tóxico, 52 Terremoto

**102 Corphish**: 1 Pistola Agua, 1 Fortaleza, 4 Malicioso, 8 Mofa, 12 Rayo Burbuja, 16 Desarme, 20 Doble Golpe, 24 Protección, 28 Tajo Umbrío, 32 Concha Filo, 36 Danza Espada, 40 Triturar, 44 Martillazo, 48 Esfuerzo, 52 Guillotina · _Huevo_: Poder Pasado, Garra Metal, Doble Filo, Acua Jet, Trapicheo, Cuchillada

**103 Crawdaunt**: 0 Meteoros, 1 Meteoros, 1 Pistola Agua, 1 Fortaleza, 1 Malicioso, 1 Mofa, 12 Rayo Burbuja, 16 Desarme, 20 Doble Golpe, 24 Protección, 28 Tajo Umbrío, 34 Concha Filo, 40 Danza Espada, 46 Triturar, 52 Martillazo, 58 Esfuerzo, 64 Guillotina

**104 Nincada**: 1 Ataque Arena, 1 Arañazo, 5 Fortaleza, 10 Falso Tortazo, 15 Bofetón Lodo, 21 Absorber, 25 Garra Metal, 30 Golpes Furia, 35 Telépata, 40 Excavar · _Huevo_: Tornado, Tajo Umbrío, Picadura, Sacrificio, Azote

**105 Ninjask**: 0 Doble Equipo, 0 Chirrido, 0 Corte Furia, 1 Doble Equipo, 1 Chirrido, 1 Corte Furia, 1 Relevo, 1 Golpe Aéreo, 1 Bofetón Lodo, 1 Garra Metal, 1 Excavar, 1 Ataque Arena, 1 Arañazo, 1 Fortaleza, 1 Falso Tortazo, 15 Agilidad, 23 Absorber, 29 Picadura, 36 Golpes Furia, 43 Telépata, 50 Cuchillada, 57 Danza Espada, 64 Tijera X

**106 Shedinja**: 1 Garra Umbría, 1 Rabia, 1 Bofetón Lodo, 1 Garra Metal, 1 Excavar, 1 Arañazo, 1 Ataque Arena, 1 Fortaleza, 1 Falso Tortazo, 15 Rayo Confuso, 23 Absorber, 29 Sombra Vil, 36 Golpes Furia, 43 Telépata, 50 Bola Sombra, 57 Rencor, 64 Golpe Fantasma

**107 Tyrogue**: 1 Placaje, 1 Refuerzo, 1 Sorpresa, 1 Foco Energía · _Huevo_: Giro Rápido, Pat. Salto Alta, Ultrapuño, Telépata, Contraataque, Onda Vacío, Puño Bala, Amago

**108 Hitmonlee**: 0 Demolición, 1 Demolición, 1 Amago, 1 Puntapié, 1 Placaje, 1 Refuerzo, 1 Sorpresa, 1 Foco Energía, 4 Doble Patada, 8 Patada Baja, 12 Aguante, 16 Desquite, 21 Vasta Guardia, 24 Patada Ígnea, 28 Telépata, 32 Megapatada, 36 A Bocajarro, 40 Inversión, 44 Pat. Salto Alta

**109 Hitmonchan**: 0 Puño Drenaje, 1 Puño Drenaje, 1 Amago, 1 Onda Vacío, 1 Puño Bala, 1 Placaje, 1 Refuerzo, 1 Sorpresa, 1 Foco Energía, 4 Ultrapuño, 8 Puño Incremento, 12 Detección, 16 Desquite, 21 Anticipo, 24 Puño Trueno, 24 Puño Hielo, 24 Puño Fuego, 28 Agilidad, 32 Megapuño, 36 A Bocajarro, 40 Contraataque, 44 Puño Certero

**110 Hitmontop**: 0 Triple Patada, 1 Triple Patada, 1 Amago, 1 Giro Rápido, 1 Placaje, 1 Refuerzo, 1 Sorpresa, 1 Foco Energía, 4 Ataque Rápido, 8 Giro Bola, 12 Detección, 16 Desquite, 21 Vasta Guardia, 21 Anticipo, 24 Golpe Bajo, 28 Agilidad, 32 Excavar, 36 A Bocajarro, 40 Contraataque, 44 Esfuerzo

**111 Pancham**: 1 Placaje, 1 Malicioso, 4 Empujón, 8 Mofa, 12 Llave Giro, 16 Puntapié, 20 Avivar, 24 Cuchillada, 28 Llave Vital, 33 Triturar, 36 Golpe Cuerpo, 40 Última Palabra, 44 Danza Amiga · _Huevo_: Último Lugar, Anticipo, Llave Corsé, Chulería, Sísmico

**112 Pangoro**: 0 Tajo Umbrío, 1 Tajo Umbrío, 1 Puño Bala, 1 Placaje, 1 Malicioso, 1 Empujón, 1 Mofa, 12 Llave Giro, 16 Puntapié, 20 Avivar, 24 Cuchillada, 28 Llave Vital, 35 Triturar, 40 Golpe Cuerpo, 46 Última Palabra, 52 Danza Amiga, 58 Machada

**113 Klink**: 1 Impactrueno, 1 Agarre, 4 Atadura, 8 Carga, 12 Rayo Carga, 16 Eco Metálico, 20 Aligerar, 24 Chispazo, 28 Chirrido, 32 Rueda Doble, 36 Fijar Blanco, 40 Cambio de Marcha, 44 Electrocañón, 48 Hiperrayo

**114 Klang**: 1 Impactrueno, 1 Agarre, 1 Atadura, 1 Carga, 12 Rayo Carga, 16 Eco Metálico, 20 Aligerar, 24 Chispazo, 28 Chirrido, 32 Rueda Doble, 36 Fijar Blanco, 42 Cambio de Marcha, 48 Electrocañón, 54 Hiperrayo

**115 Klinklang**: 1 Piñón Auxiliar, 1 Aura Magnética, 1 Impactrueno, 1 Agarre, 1 Atadura, 1 Carga, 12 Rayo Carga, 16 Eco Metálico, 20 Aligerar, 24 Chispazo, 28 Chirrido, 32 Rueda Doble, 36 Fijar Blanco, 42 Cambio de Marcha, 48 Electrocañón, 56 Hiperrayo, 64 Campo Eléctrico

**116 Combee**: 1 Dulce Aroma, 1 Tornado, 1 Estoicismo, 1 Picadura

**117 Vespiquen**: 0 Cuchillada, 1 Cuchillada, 1 Estoicismo, 1 Picadura, 1 Dulce Aroma, 1 Tornado, 1 Picotazo Veneno, 1 Rayo Confuso, 4 Corte Furia, 8 Niebla Aromática, 12 Aguijón Letal, 16 Golpes Furia, 20 Contoneo, 24 Aromaterapia, 28 Tajo Aéreo, 32 Joya de Luz, 36 Tóxico, 40 Al Ataque, 40 A Defender, 44 Mismo Destino

**118 Bronzor**: 1 Placaje, 1 Confusión, 4 Rayo Confuso, 8 Vendetta, 12 Sellar, 16 Giro Bola, 20 Hipnosis, 24 Velo Sagrado, 28 Paranormal, 32 Cuerpo Pesado, 36 Defensa Férrea, 40 Eco Metálico, 44 Premonición

**119 Bronzong**: 0 Bloqueo, 1 Bloqueo, 1 Día Soleado, 1 Meteorobola, 1 Placaje, 1 Confusión, 1 Rayo Confuso, 1 Vendetta, 12 Sellar, 16 Giro Bola, 20 Hipnosis, 24 Velo Sagrado, 28 Paranormal, 32 Cuerpo Pesado, 38 Defensa Férrea, 44 Eco Metálico, 50 Premonición, 56 Danza Lluvia

**120 Ralts**: 1 Gruñido, 1 Voz Cautivadora, 3 Doble Equipo, 6 Confusión, 9 Hipnosis, 12 Beso Drenaje, 15 Teletransporte, 18 Psicorrayo, 21 Gota Vital, 24 Encanto, 27 Paz Mental, 30 Psíquico, 33 Pulso Cura, 36 Comesueños, 39 Premonición · _Huevo_: Anulación, Mal de Ojo, Legado, Mismo Destino, Rabia, Sombra Vil, Rayo Confuso, Desarme

**121 Kirlia**: 1 Gruñido, 1 Voz Cautivadora, 1 Doble Equipo, 1 Confusión, 9 Hipnosis, 12 Beso Drenaje, 15 Teletransporte, 18 Psicorrayo, 23 Gota Vital, 28 Encanto, 33 Paz Mental, 38 Psíquico, 43 Pulso Cura, 48 Comesueños, 53 Premonición

**122 Gardevoir**: 0 Brillo Mágico, 1 Brillo Mágico, 1 Fuerza Lunar, 1 Campo de Niebla, 1 Deseo Cura, 1 Encanto, 1 Gruñido, 1 Voz Cautivadora, 1 Doble Equipo, 1 Confusión, 9 Hipnosis, 12 Beso Drenaje, 15 Teletransporte, 18 Psicorrayo, 23 Gota Vital, 28 Deseo, 35 Paz Mental, 42 Psíquico, 49 Pulso Cura, 56 Comesueños, 63 Premonición

**123 Gallade**: 0 Cuchillada, 1 Cuchillada, 1 Tajo Umbrío, 1 Gruñido, 1 Voz Cautivadora, 1 Hipnosis, 1 Beso Drenaje, 1 Sellar, 1 Psicorrayo, 1 Gota Vital, 1 Encanto, 1 Paz Mental, 1 Psíquico, 1 Comesueños, 1 Premonición, 1 Malicioso, 1 Corte Furia, 1 Doble Equipo, 1 Confusión, 9 Refuerzo, 12 Amago, 15 Teletransporte, 18 Golpe Aéreo, 23 Falso Tortazo, 28 Protección, 35 Danza Espada, 42 Psicocorte, 49 Pulso Cura, 56 Anticipo, 56 Vasta Guardia, 63 A Bocajarro

**124 Drifloon**: 1 Reducción, 1 Impresionar, 4 Tornado, 8 Foco Energía, 12 Vendetta, 16 Infortunio, 20 Bola Sombra, 24 Reserva, 24 Tragar, 24 Escupir, 29 Autodestrucción, 32 Mismo Destino, 36 Relevo, 40 Viento Afín, 44 Explosión · _Huevo_: Legado, Anulación, Niebla, Hipnosis, Niebla Clara, Despejar

**125 Drifblim**: 0 Golpe Fantasma, 1 Golpe Fantasma, 1 Absorbefuerza, 1 Reducción, 1 Impresionar, 1 Tornado, 1 Foco Energía, 12 Vendetta, 16 Infortunio, 20 Bola Sombra, 24 Reserva, 24 Tragar, 24 Escupir, 31 Autodestrucción, 36 Mismo Destino, 42 Relevo, 48 Viento Afín, 54 Explosión

**126 Gossifleur**: 1 Follaje, 1 Canto, 4 Giro Rápido, 8 Dulce Aroma, 12 Hoja Afilada, 16 Canon, 21 Ciclón de Hojas, 24 Fotosíntesis, 28 Vozarrón, 32 Aromaterapia, 36 Lluevehojas · _Huevo_: Desarrollo, Drenadoras, Abatidoras, Polvo Veneno, Paralizador, Somnífero

**127 Eldegoss**: 0 Esporagodón, 1 Esporagodón, 1 Follaje, 1 Canto, 1 Giro Rápido, 1 Dulce Aroma, 12 Hoja Afilada, 16 Canon, 23 Ciclón de Hojas, 28 Fotosíntesis, 34 Vozarrón, 40 Aromaterapia, 46 Lluevehojas, 52 Rizo Algodón

**128 Cherubi**: 1 Sol Matinal, 1 Placaje, 5 Follaje, 10 Desarrollo, 15 Refuerzo, 20 Hoja Mágica, 26 Drenadoras, 30 Derribo, 35 Tormenta Floral, 40 Abatidoras, 45 Rayo Solar · _Huevo_: Hoja Afilada, Dulce Aroma, Cosquillas, Adaptación, Aromaterapia, Pulso Cura, Deseo Cura, Rizo Defensa, Defensa Floral, Rodar

**129 Cherrim**: 0 Día Soleado, 1 Día Soleado, 1 Defensa Floral, 1 Sol Matinal, 1 Placaje, 1 Follaje, 1 Desarrollo, 15 Refuerzo, 20 Hoja Mágica, 28 Drenadoras, 34 Derribo, 41 Tormenta Floral, 48 Abatidoras, 55 Rayo Solar, 62 Danza Pétalo

**130 Stunky**: 1 Gas Venenoso, 1 Arañazo, 3 Amago, 6 Pantalla de Humo, 9 Bomba Ácida, 12 Golpes Furia, 15 Foco Energía, 18 Mordisco, 21 Carga Tóxica, 24 Chirrido, 27 Tóxico, 30 Golpe Bajo, 33 Legado, 36 Tajo Umbrío, 39 Eructo, 42 Trampa Venenosa, 45 Explosión · _Huevo_: Malicioso, Polución, Doble Filo, Impresionar, Niebla, Cuchillada

**131 Skuntank**: 0 Lanzallamas, 1 Lanzallamas, 1 Gas Venenoso, 1 Arañazo, 1 Amago, 1 Pantalla de Humo, 9 Bomba Ácida, 12 Golpes Furia, 15 Foco Energía, 18 Mordisco, 21 Carga Tóxica, 24 Chirrido, 27 Tóxico, 30 Golpe Bajo, 33 Legado, 38 Tajo Umbrío, 43 Eructo, 48 Trampa Venenosa, 53 Explosión

**132 Tympole**: 1 Eco Voz, 1 Gruñido, 4 Ácido, 8 Supersónico, 12 Disparo Lodo, 16 Canon, 20 Rayo Burbuja, 24 Azote, 28 Alboroto, 32 Acua Aro, 36 Vozarrón, 40 Agua Lodosa, 44 Danza Lluvia, 48 Hidrobomba · _Huevo_: Hidropulso, Neblina, Tóxico, Bofetón Lodo

**133 Palpitoad**: 1 Eco Voz, 1 Gruñido, 1 Ácido, 1 Supersónico, 12 Disparo Lodo, 16 Canon, 20 Rayo Burbuja, 24 Azote, 30 Alboroto, 37 Acua Aro, 42 Vozarrón, 48 Agua Lodosa, 54 Danza Lluvia, 60 Hidrobomba

**134 Seismitoad**: 0 Puño Drenaje, 1 Puño Drenaje, 1 Bilis, 1 Eco Voz, 1 Gruñido, 1 Ácido, 1 Supersónico, 12 Disparo Lodo, 16 Canon, 20 Rayo Burbuja, 24 Azote, 30 Alboroto, 39 Acua Aro, 46 Vozarrón, 54 Agua Lodosa, 62 Danza Lluvia, 70 Hidrobomba

**135 Duskull**: 1 Impresionar, 1 Malicioso, 4 Anulación, 8 Sombra Vil, 12 Rayo Confuso, 16 Tinieblas, 20 Vendetta, 24 Fuego Fatuo, 28 Mal de Ojo, 32 Infortunio, 36 Maldición, 40 Bola Sombra, 44 Premonición · _Huevo_: Divide Dolor, Rabia, Legado, Niebla

**136 Dusclops**: 0 Puño Sombra, 1 Puño Sombra, 1 Puño Fuego, 1 Puño Hielo, 1 Puño Trueno, 1 Gravedad, 1 Atadura, 1 Impresionar, 1 Malicioso, 1 Anulación, 1 Sombra Vil, 12 Rayo Confuso, 16 Tinieblas, 20 Vendetta, 24 Fuego Fatuo, 28 Mal de Ojo, 32 Infortunio, 36 Maldición, 42 Bola Sombra, 48 Premonición

**137 Dusknoir**: 1 Puño Sombra, 1 Puño Fuego, 1 Puño Hielo, 1 Puño Trueno, 1 Gravedad, 1 Atadura, 1 Impresionar, 1 Malicioso, 1 Anulación, 1 Sombra Vil, 12 Rayo Confuso, 16 Tinieblas, 20 Vendetta, 24 Fuego Fatuo, 28 Mal de Ojo, 32 Infortunio, 36 Maldición, 42 Bola Sombra, 48 Premonición, 54 Mismo Destino

**138 Machop**: 1 Patada Baja, 1 Malicioso, 4 Foco Energía, 8 Desquite, 12 Puntapié, 16 Desarme, 20 Cara Susto, 24 Llave Vital, 29 Fuerza, 32 Golpe Bis, 36 Corpulencia, 40 Sísmico, 44 Puño Dinámico, 48 Tajo Cruzado, 52 Doble Filo · _Huevo_: Contraataque, Puño Bala, Cosquillas, Anticipo, Sumisión

**139 Machoke**: 1 Patada Baja, 1 Malicioso, 1 Foco Energía, 1 Desquite, 12 Puntapié, 16 Desarme, 20 Cara Susto, 24 Llave Vital, 31 Fuerza, 36 Golpe Bis, 42 Corpulencia, 48 Sísmico, 54 Puño Dinámico, 60 Tajo Cruzado, 66 Doble Filo

**140 Machamp**: 1 Vasta Guardia, 1 Patada Baja, 1 Malicioso, 1 Foco Energía, 1 Desquite, 12 Puntapié, 16 Desarme, 20 Cara Susto, 24 Llave Vital, 31 Fuerza, 36 Golpe Bis, 42 Corpulencia, 48 Sísmico, 54 Puño Dinámico, 60 Tajo Cruzado, 66 Doble Filo

**141 Gastly**: 1 Lengüetazo, 1 Rayo Confuso, 4 Hipnosis, 8 Mal de Ojo, 12 Vendetta, 16 Rencor, 20 Maldición, 24 Infortunio, 28 Tinieblas, 32 Golpe Bajo, 36 Pulso Umbrío, 40 Bola Sombra, 44 Mismo Destino, 48 Comesueños · _Huevo_: Canto Mortal, Niebla, Impresionar, Rabia, Anulación, Niebla Clara, Polución, Clonatipo, Tóxico

**142 Haunter**: 0 Puño Sombra, 1 Puño Sombra, 1 Lengüetazo, 1 Rayo Confuso, 1 Hipnosis, 1 Mal de Ojo, 12 Vendetta, 16 Rencor, 20 Maldición, 24 Infortunio, 30 Tinieblas, 36 Golpe Bajo, 42 Pulso Umbrío, 48 Bola Sombra, 54 Mismo Destino, 60 Comesueños

**143 Gengar**: 1 Puño Sombra, 1 Canto Mortal, 1 Clonatipo, 1 Lengüetazo, 1 Rayo Confuso, 1 Hipnosis, 1 Mal de Ojo, 12 Vendetta, 16 Rencor, 20 Maldición, 24 Infortunio, 30 Tinieblas, 36 Golpe Bajo, 42 Pulso Umbrío, 48 Bola Sombra, 54 Mismo Destino, 60 Comesueños

**144 Magikarp**: 1 Salpicadura, 15 Placaje, 25 Azote

**145 Gyarados**: 0 Mordisco, 1 Mordisco, 1 Azote, 1 Salpicadura, 1 Placaje, 1 Malicioso, 1 Ciclón, 4 Torbellino, 8 Colmillo Hielo, 12 Salmuera, 16 Cara Susto, 21 Cascada, 24 Triturar, 28 Danza Lluvia, 32 Acua Cola, 36 Danza Dragón, 40 Hidrobomba, 44 Vendaval, 48 Saña, 52 Hiperrayo

**146 Goldeen**: 1 Picotazo, 1 Agitacola, 5 Supersónico, 10 Hidropulso, 15 Cornada, 20 Agilidad, 25 Acua Aro, 30 Azote, 35 Cascada, 40 Empapar, 45 Megacuerno, 50 Perforador · _Huevo_: Psicorrayo, Niebla, Acua Cola, Acupresión, Bofetón Lodo

**147 Seaking**: 1 Picotazo, 1 Agitacola, 1 Supersónico, 1 Hidropulso, 15 Cornada, 20 Agilidad, 25 Acua Aro, 30 Azote, 37 Cascada, 44 Empapar, 51 Megacuerno, 58 Perforador

**148 Remoraid**: 1 Pistola Agua, 1 Refuerzo, 4 Hidropulso, 8 Foco Energía, 12 Psicorrayo, 16 Rayo Aurora, 20 Rayo Burbuja, 24 Fijar Blanco, 28 Semilladora, 32 Rayo Hielo, 36 Hidrobomba, 40 Empapar, 44 Hiperrayo · _Huevo_: Pulpocañón, Supersónico, Niebla, Azote, Salpicar, Bomba Ácida

**149 Octillery**: 0 Pulpocañón, 1 Pulpocañón, 1 Lanzamugre, 1 Pedrada, 1 Refuerzo, 1 Pistola Agua, 1 Constricción, 1 Hidropulso, 1 Foco Energía, 12 Psicorrayo, 16 Rayo Aurora, 20 Rayo Burbuja, 24 Fijar Blanco, 30 Semilladora, 36 Rayo Hielo, 42 Hidrobomba, 48 Empapar, 54 Hiperrayo

**150 Shellder**: 1 Placaje, 1 Pistola Agua, 4 Refugio, 8 Esquirla Helada, 12 Malicioso, 16 Torbellino, 20 Supersónico, 24 Rayo Aurora, 28 Protección, 32 Concha Filo, 36 Defensa Férrea, 40 Rayo Hielo, 44 Rompecoraza, 48 Hidrobomba · _Huevo_: Rayo Burbuja, Hidropulso, Acua Aro, Gota Vital

**151 Cloyster**: 0 Carámbano, 1 Carámbano, 1 Chuzos, 1 Púas Tóxicas, 1 Púas, 1 Malicioso, 1 Torbellino, 1 Supersónico, 1 Rayo Aurora, 1 Protección, 1 Concha Filo, 1 Defensa Férrea, 1 Rayo Hielo, 1 Rompecoraza, 1 Hidrobomba, 1 Placaje, 1 Pistola Agua, 1 Refugio, 1 Esquirla Helada

**152 Feebas**: 1 Salpicadura, 15 Placaje, 25 Azote · _Huevo_: Manto Espejo, Dragoaliento, Hipnosis, Rayo Confuso, Neblina, Niebla, Cosquillas

**153 Milotic**: 0 Hidropulso, 1 Hidropulso, 1 Azote, 1 Salpicadura, 1 Placaje, 1 Constricción, 1 Pistola Agua, 4 Voz Cautivadora, 8 Ciclón, 12 Acua Aro, 16 Atracción, 20 Gota Vital, 24 Cola Dragón, 28 Recuperación, 32 Acua Cola, 36 Velo Sagrado, 40 Surf, 44 Danza Lluvia, 48 Enrosque, 52 Hidrobomba

**154 Basculin**: 1 Pistola Agua, 1 Agitacola, 4 Placaje, 8 Azote, 12 Acua Jet, 16 Mordisco, 20 Cara Susto, 24 Golpe Cabeza, 28 Empapar, 32 Triturar, 36 Derribo, 40 Sacrificio, 44 Acua Cola, 48 Saña, 52 Doble Filo, 56 Testarazo · _Huevo_: Rayo Burbuja, Esfuerzo

**155 Wishiwashi**: 1 Pistola Agua, 1 Gruñido, 4 Refuerzo, 8 Paliza, 12 Salmuera, 16 Ojos Llorosos, 20 Buceo, 24 Empapar, 28 Alboroto, 32 Acua Cola, 36 Acua Aro, 40 Esfuerzo, 44 Hidrobomba, 48 Doble Filo · _Huevo_: Neblina, Hidropulso, Derribo

**156 Pyukumuku**: 1 Relevo, 1 Fortaleza, 5 Refuerzo, 10 Mofa, 15 Velo Sagrado, 20 Contraataque, 25 Purificación, 30 Maldición, 35 Bilis, 40 Divide Dolor, 45 Recuperación, 50 Empapar, 55 Tóxico, 60 Legado · _Huevo_: Cosquillas, Rencor, Manto Espejo, Contoneo

**157 Trubbish**: 1 Destructor, 1 Gas Venenoso, 3 Reciclaje, 6 Bomba Ácida, 9 Amnesia, 12 Niebla Clara, 15 Púas Tóxicas, 18 Residuos, 21 Reserva, 21 Tragar, 24 Derribo, 27 Bomba Lodo, 30 Tóxico, 33 Eructo, 37 Divide Dolor, 39 Lanzamugre, 42 Explosión · _Huevo_: Niebla, Maldición, Ataque Arena, Aligerar, Rodar

**158 Garbodor**: 1 Destructor, 1 Derribo, 1 Garra Metal, 1 Gas Venenoso, 1 Reciclaje, 1 Bomba Ácida, 9 Amnesia, 12 Niebla Clara, 15 Púas Tóxicas, 18 Residuos, 21 Reserva, 21 Tragar, 24 Golpe Cuerpo, 27 Bomba Lodo, 30 Tóxico, 33 Eructo, 39 Divide Dolor, 43 Lanzamugre, 48 Explosión

**159 Sizzlipede**: 1 Ascuas, 1 Pantalla de Humo, 5 Constricción, 10 Mordisco, 15 Rueda Fuego, 20 Picadura, 25 Enrosque, 30 Atizar, 35 Giro Fuego, 40 Triturar, 45 Látigo Ígneo, 50 Plancha, 55 Llama Final · _Huevo_: Desarme, Estoicismo, Rodar, Rizo Defensa

**160 Centiskorch**: 1 Infierno, 1 Ascuas, 1 Pantalla de Humo, 1 Constricción, 1 Mordisco, 15 Rueda Fuego, 20 Picadura, 25 Enrosque, 32 Atizar, 39 Giro Fuego, 46 Triturar, 53 Látigo Ígneo, 60 Plancha, 67 Llama Final

**161 Rolycoly**: 1 Placaje, 1 Pantalla de Humo, 5 Giro Rápido, 10 Antiaéreo, 15 Pulimento, 20 Poder Pasado, 25 Calcinación, 30 Trampa Rocas, 35 Golpe Calor, 40 Pedrada · _Huevo_: Explosión, Bofetón Lodo, Bloqueo

**162 Carkol**: 0 Nitrocarga, 1 Nitrocarga, 1 Placaje, 1 Pantalla de Humo, 1 Giro Rápido, 1 Antiaéreo, 15 Pulimento, 20 Poder Pasado, 27 Calcinación, 35 Trampa Rocas, 41 Golpe Calor, 48 Pedrada, 55 Llama Final

**163 Coalossal**: 0 Alquitranazo, 1 Alquitranazo, 1 Nitrocarga, 1 Placaje, 1 Pantalla de Humo, 1 Giro Rápido, 1 Antiaéreo, 15 Pulimento, 20 Poder Pasado, 27 Calcinación, 37 Trampa Rocas, 45 Golpe Calor, 54 Pedrada, 63 Llama Final

**164 Diglett**: 1 Ataque Arena, 1 Arañazo, 4 Gruñido, 8 Impresionar, 12 Bofetón Lodo, 16 Terratemblor, 20 Golpe Bajo, 24 Cuchillada, 28 Tormenta Arena, 32 Excavar, 36 Tierra Viva, 40 Terremoto, 44 Fisura · _Huevo_: Poder Pasado, Golpe Cabeza, Sacrificio, Legado, Afilagarras

**164 Diglett (forma 1)**: 1 Ataque Arena, 1 Garra Metal, 4 Gruñido, 8 Impresionar, 12 Bofetón Lodo, 16 Terratemblor, 20 Golpe Bajo, 24 Cabeza de Hierro, 28 Tormenta Arena, 32 Excavar, 36 Tierra Viva, 40 Terremoto, 44 Fisura · _Huevo_: Eco Metálico, Poder Pasado, Saña, Golpe Cabeza, Sacrificio, Legado, Afilagarras

**165 Dugtrio**: 0 Bucle Arena, 1 Bucle Arena, 1 Tajo Umbrío, 1 Triataque, 1 Ataque Arena, 1 Arañazo, 1 Gruñido, 1 Impresionar, 12 Bofetón Lodo, 16 Terratemblor, 20 Golpe Bajo, 24 Cuchillada, 30 Tormenta Arena, 36 Excavar, 42 Tierra Viva, 48 Terremoto, 54 Fisura

**165 Dugtrio (forma 1)**: 0 Bucle Arena, 1 Bucle Arena, 1 Tajo Umbrío, 1 Triataque, 1 Ataque Arena, 1 Garra Metal, 1 Gruñido, 1 Impresionar, 12 Bofetón Lodo, 16 Terratemblor, 20 Golpe Bajo, 24 Cabeza de Hierro, 30 Tormenta Arena, 36 Excavar, 42 Tierra Viva, 48 Terremoto, 54 Fisura

**166 Drilbur**: 1 Bofetón Lodo, 1 Giro Rápido, 4 Arañazo, 8 Afilagarras, 12 Golpes Furia, 16 Garra Metal, 20 Tormenta Arena, 24 Garra Brutal, 28 Avalancha, 32 Excavar, 36 Danza Espada, 40 Taladradora, 44 Terremoto, 48 Fisura · _Huevo_: Eco Metálico, Sumisión, Cuchillada

**167 Excadrill**: 0 Perforador, 1 Perforador, 1 Bofetón Lodo, 1 Giro Rápido, 1 Arañazo, 1 Afilagarras, 12 Golpes Furia, 16 Garra Metal, 20 Tormenta Arena, 24 Garra Brutal, 28 Avalancha, 34 Excavar, 40 Danza Espada, 46 Taladradora, 52 Terremoto, 58 Fisura

**168 Roggenrola**: 1 Ataque Arena, 1 Placaje, 4 Fortaleza, 8 Trampa Rocas, 12 Bofetón Lodo, 16 Antiaéreo, 20 Defensa Férrea, 24 Golpe Cabeza, 28 Avalancha, 32 Pedrada, 36 Tormenta Arena, 40 Roca Afilada, 44 Explosión · _Huevo_: Maldición, Aligerar, Derribo, Gravedad, Vasta Guardia

**169 Boldore**: 0 Joya de Luz, 1 Joya de Luz, 1 Ataque Arena, 1 Placaje, 1 Fortaleza, 1 Trampa Rocas, 12 Bofetón Lodo, 16 Antiaéreo, 20 Defensa Férrea, 24 Golpe Cabeza, 30 Avalancha, 36 Pedrada, 42 Tormenta Arena, 48 Roca Afilada, 54 Explosión

**170 Gigalith**: 1 Joya de Luz, 1 Ataque Arena, 1 Placaje, 1 Fortaleza, 1 Trampa Rocas, 12 Bofetón Lodo, 16 Antiaéreo, 20 Defensa Férrea, 24 Golpe Cabeza, 30 Avalancha, 36 Pedrada, 42 Tormenta Arena, 48 Roca Afilada, 54 Explosión

**171 Timburr**: 1 Destructor, 1 Malicioso, 4 Patada Baja, 8 Lanzarrocas, 12 Foco Energía, 16 Corpulencia, 20 Avalancha, 24 Atizar, 28 Cara Susto, 32 Puño Dinámico, 36 Machada, 40 Roca Afilada, 44 Fuerza Bruta, 48 Puño Certero · _Huevo_: Contraataque, Detección, Vasta Guardia, Ultrapuño, Puño Incremento, Despejar

**172 Gurdurr**: 1 Destructor, 1 Malicioso, 1 Patada Baja, 1 Lanzarrocas, 12 Foco Energía, 16 Corpulencia, 20 Avalancha, 24 Atizar, 30 Cara Susto, 36 Puño Dinámico, 42 Machada, 48 Roca Afilada, 54 Fuerza Bruta, 60 Puño Certero

**173 Conkeldurr**: 1 Destructor, 1 Malicioso, 1 Patada Baja, 1 Lanzarrocas, 12 Foco Energía, 16 Corpulencia, 20 Avalancha, 24 Atizar, 30 Cara Susto, 36 Puño Dinámico, 42 Machada, 48 Roca Afilada, 54 Fuerza Bruta, 60 Puño Certero

**174 Woobat**: 1 Tornado, 1 Atracción, 5 Confusión, 10 Esfuerzo, 15 Aire Afilado, 20 Sellar, 25 Buena Baza, 30 Amnesia, 35 Tajo Aéreo, 40 Psíquico, 45 Paz Mental, 50 Premonición, 55 Onda Simple · _Huevo_: Desarme, Supersónico, Respiro, Camelo, Psicocambio

**175 Swoobat**: 1 Tornado, 1 Atracción, 1 Confusión, 1 Esfuerzo, 15 Aire Afilado, 20 Sellar, 25 Buena Baza, 30 Amnesia, 35 Tajo Aéreo, 40 Psíquico, 45 Paz Mental, 50 Premonición, 55 Onda Simple

**176 Noibat**: 1 Absorber, 1 Placaje, 4 Tornado, 8 Supersónico, 12 Doble Equipo, 16 Ataque Ala, 20 Mordisco, 24 Aire Afilado, 28 Remolino, 32 Superdiente, 36 Tajo Aéreo, 40 Chirrido, 44 Respiro, 49 Viento Afín, 52 Vendaval · _Huevo_: Despejar, Carga Dragón

**177 Noivern**: 0 Pulso Dragón, 1 Pulso Dragón, 1 Luz Lunar, 1 Absorber, 1 Placaje, 1 Tornado, 1 Supersónico, 12 Doble Equipo, 16 Ataque Ala, 20 Mordisco, 24 Aire Afilado, 28 Remolino, 32 Superdiente, 36 Tajo Aéreo, 40 Chirrido, 44 Respiro, 51 Viento Afín, 56 Vendaval, 62 Estruendo

**178 Onix**: 1 Placaje, 1 Fortaleza, 1 Atadura, 1 Lanzarrocas, 4 Antiaéreo, 8 Pulimento, 12 Dragoaliento, 16 Maldición, 20 Avalancha, 24 Chirrido, 28 Bucle Arena, 32 Trampa Rocas, 36 Atizar, 40 Tormenta Arena, 44 Excavar, 48 Cola Férrea, 52 Roca Afilada, 56 Doble Filo · _Huevo_: Azote, Bloqueo, Rizo Defensa, Vasta Guardia, Rodar, Cola Dragón, Testarazo

**179 Steelix**: 1 Triturar, 1 Colmillo Rayo, 1 Colmillo Hielo, 1 Colmillo Ígneo, 1 Pulimento, 1 Placaje, 1 Fortaleza, 1 Atadura, 1 Lanzarrocas, 4 Antiaéreo, 8 Aligerar, 12 Dragoaliento, 16 Maldición, 20 Avalancha, 24 Chirrido, 28 Bucle Arena, 32 Trampa Rocas, 36 Atizar, 40 Tormenta Arena, 44 Excavar, 48 Cola Férrea, 52 Roca Afilada, 56 Doble Filo, 60 Levitón

**180 Arrokuda**: 1 Picotazo, 1 Acua Jet, 6 Ataque Furia, 12 Mordisco, 18 Agilidad, 24 Buceo, 30 Aguzar, 36 Triturar, 42 Hidroariete, 48 Doble Filo · _Huevo_: Saña, Acupresión, Cuchillada, Tajo Umbrío

**181 Barraskewda**: 1 Golpe Mordaza, 1 Picotazo, 1 Acua Jet, 1 Ataque Furia, 1 Mordisco, 18 Agilidad, 24 Buceo, 32 Aguzar, 40 Triturar, 48 Hidroariete, 56 Doble Filo

**182 Meowth**: 1 Sorpresa, 1 Gruñido, 4 Amago, 8 Arañazo, 12 Día de Pago, 16 Mordisco, 20 Mofa, 24 Buena Baza, 29 Golpes Furia, 32 Chirrido, 36 Cuchillada, 40 Maquinación, 44 Carantoña · _Huevo_: Rencor, Hipnosis, Última Baza, Azote, Agitacola, Antojo

**182 Meowth (forma 1)**: 1 Sorpresa, 1 Gruñido, 4 Amago, 8 Arañazo, 12 Día de Pago, 16 Mordisco, 20 Mofa, 24 Buena Baza, 29 Golpes Furia, 32 Chirrido, 36 Tajo Umbrío, 40 Maquinación, 44 Carantoña · _Huevo_: Rencor, Hipnosis, Última Palabra, Azote, Camelo, Antojo

**182 Meowth (forma 2)**: 1 Sorpresa, 1 Gruñido, 4 Afilagarras, 8 Arañazo, 12 Día de Pago, 16 Garra Metal, 20 Mofa, 24 Contoneo, 29 Golpes Furia, 32 Chirrido, 36 Cuchillada, 40 Eco Metálico, 44 Saña · _Huevo_: Rencor, Doble Filo, Maldición, Azote, Tajo Umbrío, Antojo

**183 Perrserker**: 0 Cabeza de Hierro, 1 Cabeza de Hierro, 1 Represión Metal, 1 Defensa Férrea, 1 Sorpresa, 1 Gruñido, 1 Afilagarras, 1 Arañazo, 12 Día de Pago, 16 Garra Metal, 20 Mofa, 24 Contoneo, 31 Golpes Furia, 36 Chirrido, 42 Cuchillada, 48 Eco Metálico, 54 Saña

**184 Persian**: 0 Joya de Luz, 1 Joya de Luz, 1 Trapicheo, 1 Sorpresa, 1 Gruñido, 1 Amago, 1 Arañazo, 12 Día de Pago, 16 Mordisco, 20 Mofa, 24 Buena Baza, 31 Golpes Furia, 36 Chirrido, 42 Cuchillada, 48 Maquinación, 54 Carantoña

**184 Persian (forma 1)**: 0 Joya de Luz, 1 Joya de Luz, 1 Último Lugar, 1 Trapicheo, 1 Sorpresa, 1 Gruñido, 1 Amago, 1 Arañazo, 12 Día de Pago, 16 Mordisco, 20 Mofa, 24 Buena Baza, 31 Golpes Furia, 36 Chirrido, 42 Tajo Umbrío, 48 Maquinación, 54 Carantoña

**185 Milcery**: 1 Placaje, 1 Niebla Aromática, 5 Beso Dulce, 10 Dulce Aroma, 15 Beso Drenaje, 20 Aromaterapia, 25 Atracción, 30 Armadura Ácida, 35 Brillo Mágico, 40 Recuperación, 45 Campo de Niebla, 50 Danza Amiga · _Huevo_: Ojitos Tiernos, Última Baza

**186 Alcremie**: 0 Decoración, 1 Decoración, 1 Placaje, 1 Niebla Aromática, 1 Beso Dulce, 1 Dulce Aroma, 15 Beso Drenaje, 20 Aromaterapia, 25 Atracción, 30 Armadura Ácida, 35 Brillo Mágico, 40 Recuperación, 45 Campo de Niebla, 50 Danza Amiga

**187 Cutiefly**: 1 Absorber, 1 Viento Feérico, 6 Paralizador, 12 Dulce Aroma, 18 Beso Drenaje, 24 Estoicismo, 30 Aromaterapia, 36 Trapicheo, 42 Brillo Mágico, 48 Zumbido, 54 Danza Aleteo · _Huevo_: Fuerza Lunar, Red Viscosa, Niebla Aromática

**188 Ribombee**: 0 Bola de Polen, 1 Bola de Polen, 1 Antojo, 1 Absorber, 1 Viento Feérico, 1 Paralizador, 1 Dulce Aroma, 18 Beso Drenaje, 24 Estoicismo, 32 Aromaterapia, 40 Trapicheo, 48 Brillo Mágico, 56 Zumbido, 64 Danza Aleteo

**189 Ferroseed**: 1 Placaje, 1 Fortaleza, 5 Garra Metal, 10 Pin Misil, 15 Arraigo, 20 Cañón Resplandor, 25 Cabeza de Hierro, 30 Autodestrucción, 35 Defensa Férrea, 41 Maldición, 45 Giro Bola, 50 Explosión · _Huevo_: Drenadoras, Gravedad, Bomba Ácida, Tóxico, Desarme

**190 Ferrothorn**: 0 Latigazo, 1 Latigazo, 1 Placaje, 1 Fortaleza, 1 Garra Metal, 1 Pin Misil, 15 Arraigo, 20 Cañón Resplandor, 25 Cabeza de Hierro, 30 Autodestrucción, 35 Defensa Férrea, 43 Maldición, 49 Giro Bola, 56 Explosión

**191 Pumpkaboo**: 1 Halloween, 1 Impresionar, 4 Sombra Vil, 8 Rayo Confuso, 12 Halloween, 12 Hoja Afilada, 16 Drenadoras, 20 Semilladora, 24 Halloween, 24 Cara Susto, 28 Abatidoras, 32 Bomba Germen, 36 Halloween, 36 Bola Sombra, 40 Truco, 44 Divide Dolor · _Huevo_: Anulación, Mismo Destino, Maldición

**192 Gourgeist**: 1 Explosión, 1 Fuerza Lunar, 1 Halloween, 1 Impresionar, 1 Sombra Vil, 1 Rayo Confuso, 12 Halloween, 12 Hoja Afilada, 16 Drenadoras, 20 Semilladora, 24 Halloween, 24 Cara Susto, 28 Abatidoras, 32 Bomba Germen, 36 Halloween, 36 Bola Sombra, 40 Truco, 44 Divide Dolor, 48 Golpe Fantasma

**193 Pichu**: 1 Impactrueno, 1 Agitacola, 4 Camaradería, 8 Beso Dulce, 12 Moflete Estático, 16 Maquinación, 20 Encanto · _Huevo_: Presente, Deseo, Carga, Sorpresa, Cosquillas, Azote, Voz Cautivadora

**194 Pikachu**: 1 Camaradería, 1 Beso Dulce, 1 Moflete Estático, 1 Maquinación, 1 Encanto, 1 Impactrueno, 1 Agitacola, 1 Gruñido, 1 Ataque Rápido, 4 Onda Trueno, 8 Doble Equipo, 12 Bola Voltio, 16 Amago, 20 Chispa, 24 Agilidad, 28 Atizar, 32 Chispazo, 36 Rayo, 40 Pantalla de Luz, 44 Trueno

**195 Raichu**: 0 Puño Trueno, 1 Puño Trueno, 1 Camaradería, 1 Beso Dulce, 1 Moflete Estático, 1 Maquinación, 1 Encanto, 1 Onda Trueno, 1 Doble Equipo, 1 Bola Voltio, 1 Amago, 1 Chispa, 1 Agilidad, 1 Atizar, 1 Chispazo, 1 Rayo, 1 Pantalla de Luz, 1 Trueno, 1 Impactrueno, 1 Agitacola, 1 Gruñido, 1 Ataque Rápido

**196 Eevee**: 1 Antojo, 1 Refuerzo, 1 Placaje, 1 Gruñido, 1 Agitacola, 5 Ataque Arena, 10 Ataque Rápido, 15 Ojitos Tiernos, 20 Meteoros, 25 Mordisco, 30 Copión, 35 Relevo, 40 Derribo, 45 Encanto, 50 Doble Filo, 55 Última Baza · _Huevo_: Azote, Maldición, Cosquillas, Bostezo, Detección, Doble Patada, Bofetón Lodo, Deseo

**197 Vaporeon**: 0 Pistola Agua, 1 Pistola Agua, 1 Antojo, 1 Meteoros, 1 Mordisco, 1 Copión, 1 Relevo, 1 Derribo, 1 Encanto, 1 Doble Filo, 1 Refuerzo, 1 Placaje, 1 Gruñido, 1 Agitacola, 5 Ataque Arena, 10 Ataque Rápido, 15 Ojitos Tiernos, 20 Niebla, 25 Hidropulso, 30 Rayo Aurora, 35 Acua Aro, 40 Agua Lodosa, 45 Armadura Ácida, 50 Hidrobomba, 55 Última Baza

**198 Jolteon**: 0 Impactrueno, 1 Impactrueno, 1 Antojo, 1 Meteoros, 1 Mordisco, 1 Copión, 1 Relevo, 1 Derribo, 1 Encanto, 1 Doble Filo, 1 Refuerzo, 1 Placaje, 1 Gruñido, 1 Agitacola, 5 Ataque Arena, 10 Ataque Rápido, 15 Ojitos Tiernos, 20 Onda Trueno, 25 Doble Patada, 30 Colmillo Rayo, 35 Pin Misil, 40 Chispazo, 45 Agilidad, 50 Trueno, 55 Última Baza

**199 Flareon**: 0 Ascuas, 1 Ascuas, 1 Antojo, 1 Meteoros, 1 Copión, 1 Relevo, 1 Derribo, 1 Encanto, 1 Doble Filo, 1 Refuerzo, 1 Placaje, 1 Gruñido, 1 Agitacola, 5 Ataque Arena, 10 Ataque Rápido, 15 Ojitos Tiernos, 20 Polución, 25 Mordisco, 30 Colmillo Ígneo, 35 Giro Fuego, 40 Humareda, 45 Cara Susto, 50 Envite Ígneo, 55 Última Baza

**200 Espeon**: 0 Confusión, 1 Confusión, 1 Antojo, 1 Mordisco, 1 Copión, 1 Relevo, 1 Derribo, 1 Encanto, 1 Doble Filo, 1 Refuerzo, 1 Placaje, 1 Gruñido, 1 Agitacola, 5 Ataque Arena, 10 Ataque Rápido, 15 Ojitos Tiernos, 20 Meteoros, 25 Psicorrayo, 30 Sol Matinal, 35 Cambiafuerza, 40 Psíquico, 45 Autosugestión, 50 Premonición, 55 Última Baza

**201 Umbreon**: 0 Alarido, 1 Alarido, 1 Antojo, 1 Meteoros, 1 Mordisco, 1 Copión, 1 Relevo, 1 Derribo, 1 Encanto, 1 Doble Filo, 1 Refuerzo, 1 Placaje, 1 Gruñido, 1 Agitacola, 5 Ataque Arena, 10 Ataque Rápido, 15 Ojitos Tiernos, 20 Rayo Confuso, 25 Buena Baza, 30 Luz Lunar, 35 Cambiadefensa, 40 Pulso Umbrío, 45 Chirrido, 50 Mal de Ojo, 55 Última Baza

**202 Leafeon**: 0 Hoja Afilada, 1 Hoja Afilada, 1 Antojo, 1 Meteoros, 1 Mordisco, 1 Copión, 1 Relevo, 1 Derribo, 1 Encanto, 1 Doble Filo, 1 Refuerzo, 1 Placaje, 1 Gruñido, 1 Agitacola, 5 Ataque Arena, 10 Ataque Rápido, 15 Ojitos Tiernos, 20 Drenadoras, 25 Hoja Mágica, 30 Fotosíntesis, 35 Día Soleado, 40 Gigadrenado, 45 Danza Espada, 50 Hoja Aguda, 55 Última Baza

**203 Glaceon**: 0 Viento Hielo, 1 Viento Hielo, 1 Antojo, 1 Meteoros, 1 Copión, 1 Relevo, 1 Derribo, 1 Encanto, 1 Doble Filo, 1 Refuerzo, 1 Placaje, 1 Gruñido, 1 Agitacola, 5 Ataque Arena, 10 Ataque Rápido, 15 Ojitos Tiernos, 20 Esquirla Helada, 25 Mordisco, 30 Colmillo Hielo, 35 Granizo, 40 Liofilización, 45 Manto Espejo, 50 Ventisca, 55 Última Baza

**204 Sylveon**: 0 Voz Cautivadora, 1 Voz Cautivadora, 1 Antojo, 1 Mordisco, 1 Copión, 1 Relevo, 1 Derribo, 1 Encanto, 1 Doble Filo, 1 Refuerzo, 1 Placaje, 1 Gruñido, 1 Agitacola, 5 Ataque Arena, 10 Ataque Rápido, 15 Ojitos Tiernos, 20 Meteoros, 25 Pantalla de Luz, 30 Beso Drenaje, 35 Campo de Niebla, 40 Intercambio, 45 Autosugestión, 50 Fuerza Lunar, 55 Última Baza

**205 Applin**: 1 Refugio, 1 Impresionar · _Huevo_: Golpe Bajo, Rodar, Rizo Defensa, Reciclaje

**206 Flapple**: 0 Ataque Ala, 1 Ataque Ala, 1 Reciclaje, 1 Refugio, 1 Impresionar, 1 Desarrollo, 1 Ciclón, 4 Bomba Ácida, 8 Acróbata, 12 Drenadoras, 16 Protección, 20 Dragoaliento, 24 Danza Dragón, 28 Pulso Dragón, 32 Fuerza G, 36 Defensa Férrea, 40 Vuelo, 44 Carga Dragón

**207 Appletun**: 0 Golpe Cabeza, 1 Golpe Cabeza, 1 Reciclaje, 1 Refugio, 1 Impresionar, 1 Desarrollo, 1 Dulce Aroma, 4 Maldición, 8 Pisotón, 12 Drenadoras, 16 Protección, 20 Semilladora, 24 Recuperación, 28 Ácido Málico, 32 Golpe Cuerpo, 36 Defensa Férrea, 40 Pulso Dragón, 44 Energibola

**208 Espurr**: 1 Arañazo, 1 Malicioso, 3 Sorpresa, 6 Voz Cautivadora, 9 Confusión, 18 Antojo, 21 Psicorrayo, 30 Pantalla de Luz, 30 Reflejo, 33 Psicocarga · _Huevo_: Bostezo, Cosquillas

**209 Meowstic**: 1 Mal de Ojo, 1 Arañazo, 1 Malicioso, 1 Sorpresa, 1 Voz Cautivadora, 9 Confusión, 12 Refuerzo, 15 Encanto, 18 Antojo, 21 Psicorrayo, 24 Golpe Bajo, 29 Imitación, 34 Pantalla de Luz, 34 Reflejo, 39 Psicocarga, 44 Sellar, 49 Anticipo, 54 Psíquico, 59 Campo de Niebla

**210 Swirlix**: 1 Placaje, 1 Dulce Aroma, 3 Camaradería, 6 Viento Feérico, 9 Aromaterapia, 12 Beso Drenaje, 15 Llanto Falso, 18 Canon, 21 Disparo Demora, 24 Esporagodón, 27 Energibola, 30 Deseo, 33 Carantoña, 36 Rizo Algodón, 39 Esfuerzo · _Huevo_: Cede Paso, Bostezo, Copión, Red Viscosa

**211 Slurpuff**: 1 Placaje, 1 Dulce Aroma, 1 Camaradería, 1 Viento Feérico, 9 Aromaterapia, 12 Beso Drenaje, 15 Llanto Falso, 18 Canon, 21 Disparo Demora, 24 Esporagodón, 27 Energibola, 30 Deseo, 33 Carantoña, 36 Rizo Algodón, 39 Esfuerzo, 42 Red Viscosa

**212 Spritzee**: 1 Viento Feérico, 1 Dulce Aroma, 3 Beso Dulce, 6 Eco Voz, 9 Beso Drenaje, 12 Aromaterapia, 15 Beso Drenaje, 18 Atracción, 21 Azote, 24 Campo de Niebla, 27 Psíquico, 30 Encanto, 33 Paz Mental, 36 Fuerza Lunar, 39 Intercambio · _Huevo_: Anulación, Deseo, Cede Paso

**213 Aromatisse**: 1 Niebla Aromática, 1 Pulso Cura, 1 Viento Feérico, 1 Dulce Aroma, 1 Beso Dulce, 1 Eco Voz, 9 Voz Cautivadora, 12 Aromaterapia, 15 Beso Drenaje, 18 Atracción, 21 Azote, 24 Campo de Niebla, 27 Psíquico, 30 Encanto, 33 Paz Mental, 36 Fuerza Lunar, 39 Intercambio, 42 Autosugestión

**214 Dewpider**: 1 Pistola Agua, 1 Acoso, 4 Picadura, 8 Mordisco, 12 Rayo Burbuja, 16 Acua Aro, 20 Golpe Cabeza, 24 Triturar, 28 Empapar, 32 Danza Amiga, 36 Plancha, 40 Hidroariete, 44 Chupavidas, 48 Manto Espejo · _Huevo_: Isofuerza, Reserva, Escupir, Red Viscosa

**215 Araquanid**: 1 Vasta Guardia, 1 Pistola Agua, 1 Acoso, 1 Picadura, 1 Mordisco, 12 Rayo Burbuja, 16 Acua Aro, 20 Golpe Cabeza, 26 Triturar, 32 Empapar, 38 Danza Amiga, 44 Plancha, 50 Hidroariete, 56 Chupavidas, 62 Manto Espejo

**216 Wynaut**: 1 Contraataque, 1 Manto Espejo, 1 Velo Sagrado, 1 Mismo Destino, 1 Salpicadura, 1 Encanto, 1 Otra Vez, 1 Amnesia

**217 Wobbuffet**: 0 Contraataque, 0 Manto Espejo, 0 Velo Sagrado, 0 Mismo Destino, 1 Salpicadura, 1 Encanto, 1 Otra Vez, 1 Amnesia, 1 Contraataque, 1 Manto Espejo, 1 Velo Sagrado, 1 Mismo Destino

**218 Farfetch’d**: 1 Picotazo, 1 Ataque Arena, 5 Malicioso, 10 Corte Furia, 15 Corte, 20 Golpe Aéreo, 25 Aire Afilado, 30 Desarme, 35 Falso Tortazo, 40 Cuchillada, 45 Danza Espada, 50 Tajo Aéreo, 55 Hoja Aguda, 60 Agilidad, 65 Pájaro Osado · _Huevo_: Tornado, Ataque Rápido, Azote, Danza Pluma, Maldición, Antojo, Tajo Umbrío, Respiro, Onda Simple, Escaramuza, Sacrificio, Amago, Ataque Aéreo

**218 Farfetch’d (forma 1)**: 1 Picotazo, 1 Ataque Arena, 5 Malicioso, 10 Corte Furia, 15 Golpe Roca, 20 Giro Vil, 25 Detección, 30 Desarme, 35 Despejar, 40 Demolición, 45 Danza Espada, 50 Atizar, 55 Hoja Aguda, 60 Sacrificio, 65 Pájaro Osado · _Huevo_: Contraataque, Ataque Rápido, Azote, Anticipo, Maldición, Antojo, Tajo Umbrío, Onda Simple, Doble Filo, Amago, Ataque Aéreo

**219 Sirfetch’d**: 0 Defensa Férrea, 1 Defensa Férrea, 1 Escaramuza, 1 Picotazo, 1 Ataque Arena, 1 Malicioso, 1 Corte Furia, 15 Golpe Roca, 20 Giro Vil, 25 Detección, 30 Desarme, 35 Despejar, 40 Demolición, 45 Danza Espada, 50 Atizar, 55 Hoja Aguda, 60 Sacrificio, 65 Pájaro Osado, 70 Asalto Estelar

**220 Chinchou**: 1 Pistola Agua, 1 Supersónico, 4 Bola Voltio, 8 Onda Trueno, 12 Rayo Burbuja, 16 Rayo Confuso, 20 Chispa, 24 Carga, 28 Chispazo, 32 Acua Aro, 36 Azote, 40 Derribo, 44 Hidrobomba · _Huevo_: Psicorrayo, Neblina, Hidropulso, Empapar

**221 Lanturn**: 0 Reserva, 0 Tragar, 0 Escupir, 1 Reserva, 1 Tragar, 1 Escupir, 1 Onda Anómala, 1 Pistola Agua, 1 Supersónico, 1 Bola Voltio, 1 Onda Trueno, 12 Rayo Burbuja, 16 Rayo Confuso, 20 Chispa, 24 Carga, 30 Chispazo, 36 Acua Aro, 42 Azote, 48 Derribo, 54 Hidrobomba

**222 Croagunk**: 1 Picotazo Veneno, 1 Bofetón Lodo, 4 Impresionar, 8 Mofa, 12 Camelo, 16 Desquite, 20 Carga Tóxica, 24 Golpe Bajo, 28 Contoneo, 32 Puya Nociva, 36 Tóxico, 40 Maquinación, 44 Bomba Lodo, 48 Eructo · _Huevo_: Amago, Puño Dinámico, Golpe Cabeza, Onda Vacío, Sorpresa, Tajo Cruzado, Puño Bala, Contraataque, Anticipo

**223 Toxicroak**: 1 Picotazo Veneno, 1 Bofetón Lodo, 1 Impresionar, 1 Mofa, 12 Camelo, 16 Desquite, 20 Carga Tóxica, 24 Golpe Bajo, 28 Contoneo, 32 Puya Nociva, 36 Tóxico, 42 Maquinación, 48 Bomba Lodo, 54 Eructo

**224 Scraggy**: 1 Patada Baja, 1 Malicioso, 4 Vendetta, 8 Golpe Cabeza, 12 Ataque Arena, 16 Imagen, 20 Protección, 24 Paliza, 28 Cara Susto, 32 Demolición, 36 Contoneo, 40 Triturar, 44 Pat. Salto Alta, 48 Puño Certero, 52 Testarazo · _Huevo_: Contraataque, Detección, Sorpresa, Anticipo, Puño Incremento, Bomba Ácida

**225 Scrafty**: 1 Patada Baja, 1 Malicioso, 1 Vendetta, 1 Golpe Cabeza, 12 Ataque Arena, 16 Imagen, 20 Protección, 24 Paliza, 28 Cara Susto, 32 Demolición, 36 Contoneo, 42 Triturar, 48 Pat. Salto Alta, 54 Puño Certero, 60 Testarazo

**226 Stunfisk**: 1 Bofetón Lodo, 1 Placaje, 1 Pistola Agua, 1 Impactrueno, 5 Aguante, 10 Disparo Lodo, 15 Desquite, 20 Carga, 25 Golpe Bajo, 30 Campo Eléctrico, 35 Bote, 40 Agua Lodosa, 45 Chispazo, 50 Azote, 55 Fisura · _Huevo_: Bostezo, Impresionar, Maldición, Rencor, Chispa, Divide Dolor, Clonatipo

**227 Shuckle**: 1 Refugio, 1 Constricción, 5 Rodar, 10 Estoicismo, 15 Lanzarrocas, 20 Velo Sagrado, 25 Descanso, 30 Picadura, 35 Isofuerza, 35 Isoguardia, 40 Avalancha, 45 Bilis, 50 Red Viscosa, 55 Truco Fuerza, 60 Roca Afilada, 65 Rompecoraza · _Huevo_: Dulce Aroma, Desarme, Acupresión, Ácido, Sacrificio, Rizo Defensa, Acoso, Tóxico, Antojo

**228 Barboach**: 1 Bofetón Lodo, 1 Pistola Agua, 6 Descanso, 6 Ronquido, 12 Hidropulso, 18 Amnesia, 24 Acua Cola, 31 Agua Lodosa, 36 Terremoto, 42 Premonición, 48 Fisura · _Huevo_: Saña, Chispa, Azote, Derribo

**229 Whiscash**: 0 Saña, 1 Saña, 1 Eructo, 1 Cabezazo Zen, 1 Cosquillas, 1 Bofetón Lodo, 1 Pistola Agua, 1 Descanso, 1 Ronquido, 12 Hidropulso, 18 Amnesia, 24 Acua Cola, 33 Agua Lodosa, 40 Terremoto, 48 Premonición, 56 Fisura

**230 Shellos**: 1 Pistola Agua, 1 Bofetón Lodo, 5 Fortaleza, 10 Recuperación, 15 Hidropulso, 20 Poder Pasado, 25 Golpe Cuerpo, 31 Agua Lodosa, 35 Tierra Viva, 40 Danza Lluvia, 45 Legado · _Huevo_: Contraataque, Manto Espejo, Reserva, Tragar, Escupir, Bostezo, Maldición, Residuos, Niebla Clara, Neblina, Armadura Ácida

**231 Gastrodon**: 1 Pistola Agua, 1 Bofetón Lodo, 1 Fortaleza, 1 Recuperación, 15 Hidropulso, 20 Poder Pasado, 25 Golpe Cuerpo, 33 Agua Lodosa, 39 Tierra Viva, 46 Danza Lluvia, 53 Legado

**232 Wimpod**: 1 Estoicismo, 1 Ataque Arena, 1 Rizo Defensa · _Huevo_: Garra Metal, Vasta Guardia, Fortaleza, Acua Jet, Rodar

**233 Golisopod**: 0 Escaramuza, 1 Escaramuza, 1 Estoicismo, 1 Ataque Arena, 1 Rizo Defensa, 1 Rencor, 4 Golpe Roca, 8 Corte Furia, 12 Disparo Lodo, 16 Picadura, 20 Defensa Férrea, 24 Golpe Bajo, 28 Cuchillada, 32 Concha Filo, 36 Pin Misil, 40 Danza Espada, 44 Hidroariete

**234 Binacle**: 1 Bofetón Lodo, 1 Arañazo, 4 Refugio, 8 Pistola Agua, 12 Corte Furia, 16 Golpes Furia, 20 Poder Pasado, 24 Pulimento, 28 Cuchillada, 32 Afilagarras, 36 Concha Filo, 40 Rompecoraza, 44 Tajo Cruzado · _Huevo_: Trapicheo, Tajo Umbrío, Ataque Arena

**235 Barbaracle**: 1 Cabezazo, 1 Bofetón Lodo, 1 Arañazo, 1 Refugio, 1 Pistola Agua, 12 Corte Furia, 16 Golpes Furia, 20 Poder Pasado, 24 Pulimento, 28 Cuchillada, 32 Afilagarras, 36 Concha Filo, 42 Rompecoraza, 48 Tajo Cruzado, 54 Roca Afilada

**236 Corsola**: 1 Placaje, 1 Fortaleza, 5 Pistola Agua, 10 Acua Aro, 15 Aguante, 20 Poder Pasado, 25 Rayo Burbuja, 30 Azote, 35 Gota Vital, 40 Joya de Luz, 45 Tierra Viva, 50 Recuperación, 55 Manto Espejo · _Huevo_: Neblina, Rayo Confuso, Adaptación, Maldición, Hidropulso, Testarazo

**236 Corsola (forma 1)**: 1 Placaje, 1 Fortaleza, 5 Impresionar, 10 Anulación, 15 Rencor, 20 Poder Pasado, 25 Infortunio, 30 Maldición, 35 Absorbefuerza, 40 Joya de Luz, 45 Tinieblas, 50 Rabia, 55 Manto Espejo · _Huevo_: Niebla, Rayo Confuso, Adaptación, Mismo Destino, Hidropulso, Testarazo

**237 Cursola**: 1 Canto Mortal, 1 Placaje, 1 Fortaleza, 1 Impresionar, 1 Anulación, 15 Rencor, 20 Poder Pasado, 25 Infortunio, 30 Maldición, 35 Absorbefuerza, 40 Joya de Luz, 45 Tinieblas, 50 Rabia, 55 Manto Espejo

**238 Impidimp**: 1 Sorpresa, 1 Confidencia, 4 Mordisco, 8 Camelo, 12 Llanto Falso, 16 Buena Baza, 20 Contoneo, 24 Golpe Bajo, 28 Tormento, 33 Pulso Umbrío, 36 Maquinación, 40 Carantoña, 44 Juego Sucio

**239 Morgrem**: 0 Irreverencia, 1 Irreverencia, 1 Sorpresa, 1 Confidencia, 1 Mordisco, 1 Camelo, 12 Llanto Falso, 16 Buena Baza, 20 Contoneo, 24 Golpe Bajo, 28 Tormento, 35 Pulso Umbrío, 40 Maquinación, 46 Carantoña, 52 Juego Sucio

**240 Grimmsnarl**: 0 Choque Anímico, 1 Choque Anímico, 1 Irreverencia, 1 Corpulencia, 1 Puño Incremento, 1 Sorpresa, 1 Confidencia, 1 Mordisco, 1 Camelo, 12 Llanto Falso, 16 Buena Baza, 20 Contoneo, 24 Golpe Bajo, 28 Tormento, 35 Pulso Umbrío, 40 Maquinación, 48 Carantoña, 56 Juego Sucio, 64 Machada

**241 Hatenna**: 1 Confusión, 1 Camaradería, 5 Gota Vital, 10 Voz Cautivadora, 15 Aromaterapia, 20 Psicorrayo, 25 Pulso Cura, 30 Brillo Mágico, 35 Paz Mental, 40 Psíquico, 45 Deseo Cura · _Huevo_: Niebla Aromática, Moflete Estático, Cede Paso, Último Lugar

**242 Hattrem**: 0 Giro Vil, 1 Giro Vil, 1 Confusión, 1 Camaradería, 1 Gota Vital, 1 Voz Cautivadora, 15 Aromaterapia, 20 Psicorrayo, 25 Pulso Cura, 30 Brillo Mágico, 37 Paz Mental, 44 Psíquico, 51 Deseo Cura

**243 Hatterene**: 0 Psicocorte, 1 Psicocorte, 1 Giro Vil, 1 Confusión, 1 Camaradería, 1 Gota Vital, 1 Voz Cautivadora, 15 Aromaterapia, 20 Psicorrayo, 25 Pulso Cura, 30 Brillo Mágico, 37 Paz Mental, 46 Psíquico, 55 Deseo Cura, 64 Polvo Mágico

**244 Salandit**: 1 Arañazo, 1 Gas Venenoso, 5 Polución, 10 Ascuas, 15 Colmillo Veneno, 20 Dulce Aroma, 25 Maquinación, 30 Calcinación, 35 Carga Tóxica, 40 Pulso Dragón, 45 Trampa Venenosa, 50 Lanzallamas, 55 Tóxico, 60 Esfuerzo · _Huevo_: Eructo, Ataque Arena, Sorpresa, Bofetón Lodo

**245 Salazzle**: 0 Látigo Ígneo, 1 Látigo Ígneo, 1 Desarme, 1 Otra Vez, 1 Tormento, 1 Contoneo, 1 Anulación, 1 Arañazo, 1 Esfuerzo, 1 Destructor, 1 Gas Venenoso, 1 Polución, 1 Ascuas, 15 Colmillo Veneno, 20 Dulce Aroma, 25 Maquinación, 30 Calcinación, 37 Carga Tóxica, 44 Pulso Dragón, 51 Trampa Venenosa, 58 Lanzallamas, 65 Tóxico

**246 Pawniard**: 1 Arañazo, 1 Malicioso, 5 Corte Furia, 10 Garra Metal, 15 Tormento, 20 Cara Susto, 25 Buena Baza, 30 Eco Metálico, 35 Cuchillada, 40 Tajo Umbrío, 45 Defensa Férrea, 50 Aguzar, 55 Cabeza de Hierro, 60 Danza Espada, 65 Guillotina · _Huevo_: Golpe Bajo, Golpe Cabeza, Mal de Ojo, Anticipo

**247 Bisharp**: 1 Represión Metal, 1 Arañazo, 1 Malicioso, 1 Corte Furia, 1 Garra Metal, 15 Tormento, 20 Cara Susto, 25 Buena Baza, 30 Eco Metálico, 35 Cuchillada, 40 Tajo Umbrío, 45 Defensa Férrea, 50 Aguzar, 57 Cabeza de Hierro, 64 Danza Espada, 71 Guillotina

**248 Throh**: 1 Atadura, 1 Malicioso, 5 Foco Energía, 10 Llave Giro, 15 Vasta Guardia, 20 Desquite, 25 Corpulencia, 30 Llave Corsé, 35 Llave Vital, 40 Sísmico, 45 Aguante, 50 Inversión, 55 Fuerza Bruta

**249 Sawk**: 1 Golpe Roca, 1 Malicioso, 5 Foco Energía, 10 Doble Patada, 15 Anticipo, 20 Puntapié, 25 Corpulencia, 30 Represalia, 35 Demolición, 40 Contraataque, 45 Aguante, 50 Inversión, 55 A Bocajarro

**250 Koffing**: 1 Gas Venenoso, 1 Placaje, 4 Polución, 8 Pantalla de Humo, 12 Niebla Clara, 16 Buena Baza, 20 Residuos, 24 Niebla, 28 Autodestrucción, 32 Bomba Lodo, 36 Tóxico, 40 Eructo, 44 Explosión, 48 Legado, 52 Mismo Destino · _Huevo_: Psicorrayo, Divide Dolor, Rabia, Rencor, Maldición, Reserva, Tragar, Escupir

**251 Weezing**: 0 Doble Golpe, 1 Doble Golpe, 1 Onda Ígnea, 1 Gas Venenoso, 1 Placaje, 1 Polución, 1 Pantalla de Humo, 12 Niebla Clara, 16 Buena Baza, 20 Residuos, 24 Niebla, 28 Autodestrucción, 32 Bomba Lodo, 38 Tóxico, 44 Eructo, 50 Explosión, 56 Legado, 62 Mismo Destino

**252 Bonsly**: 1 Llanto Falso, 1 Copión, 4 Azote, 8 Lanzarrocas, 12 Bloqueo, 16 Mimético, 20 Tumba Rocas, 24 Ojos Llorosos, 28 Golpe Bajo, 32 Avalancha, 36 Patada Baja, 40 Contraataque, 44 Doble Filo · _Huevo_: Golpe Cabeza, Fortaleza, Rizo Defensa, Maldición, Rodar, Pulimento

**253 Sudowoodo**: 0 Atizar, 1 Atizar, 1 Roca Afilada, 1 Machada, 1 Mazazo, 1 Llanto Falso, 1 Copión, 1 Azote, 1 Lanzarrocas, 12 Bloqueo, 16 Mimético, 20 Tumba Rocas, 24 Ojos Llorosos, 28 Golpe Bajo, 32 Avalancha, 36 Patada Baja, 40 Contraataque, 44 Doble Filo, 48 Testarazo · _Huevo_: Golpe Cabeza, Fortaleza, Rizo Defensa, Maldición, Rodar, Pulimento

**254 Cleffa**: 1 Salpicadura, 1 Destructor, 1 Copión, 4 Canto, 8 Beso Dulce, 12 Voz Cautivadora, 16 Otra Vez, 20 Encanto · _Huevo_: Presente, Deseo, Aromaterapia, Cosquillas, Pulso Cura

**255 Clefairy**: 1 Canto, 1 Beso Dulce, 1 Voz Cautivadora, 1 Otra Vez, 1 Encanto, 1 Salpicadura, 1 Destructor, 1 Copión, 1 Gruñido, 1 Rizo Defensa, 4 Poder Reserva, 8 Reducción, 12 Cede Paso, 16 Gota Vital, 20 Metrónomo, 24 Luz Lunar, 28 Gravedad, 32 Puño Meteoro, 36 Señuelo, 40 Masa Cósmica, 44 Fuerza Lunar, 48 Deseo Cura

**256 Clefable**: 1 Canto, 1 Beso Dulce, 1 Voz Cautivadora, 1 Otra Vez, 1 Encanto, 1 Poder Reserva, 1 Reducción, 1 Cede Paso, 1 Gota Vital, 1 Metrónomo, 1 Luz Lunar, 1 Gravedad, 1 Puño Meteoro, 1 Señuelo, 1 Masa Cósmica, 1 Fuerza Lunar, 1 Deseo Cura, 1 Salpicadura, 1 Destructor, 1 Copión, 1 Gruñido, 1 Rizo Defensa

**257 Togepi**: 1 Gruñido, 1 Destructor, 4 Beso Dulce, 8 Gota Vital, 12 Encanto, 16 Poder Pasado, 20 Bostezo, 24 Metrónomo, 28 Cede Paso, 32 Doble Filo, 36 Velo Sagrado, 40 Señuelo, 44 Relevo, 48 Última Baza, 52 Deseo · _Huevo_: Presente, Picotazo, Psicocambio, Paranormal, Sol Matinal, Golpe Aéreo

**258 Togetic**: 0 Viento Feérico, 1 Viento Feérico, 1 Gruñido, 1 Destructor, 1 Beso Dulce, 1 Gota Vital, 12 Encanto, 16 Poder Pasado, 20 Bostezo, 24 Metrónomo, 28 Cede Paso, 32 Doble Filo, 36 Velo Sagrado, 40 Señuelo, 44 Relevo, 48 Última Baza, 52 Deseo

**259 Togekiss**: 0 Tajo Aéreo, 1 Tajo Aéreo, 1 Viento Feérico, 1 Ataque Aéreo, 1 Esfera Aural, 1 Veloc. Extrema, 1 Triataque, 1 Encanto, 1 Poder Pasado, 1 Bostezo, 1 Metrónomo, 1 Cede Paso, 1 Doble Filo, 1 Velo Sagrado, 1 Señuelo, 1 Relevo, 1 Última Baza, 1 Deseo, 1 Gruñido, 1 Destructor, 1 Beso Dulce, 1 Gota Vital

**260 Munchlax**: 1 Lengüetazo, 1 Placaje, 4 Rizo Defensa, 8 Reciclaje, 12 Antojo, 16 Mordisco, 20 Reserva, 20 Tragar, 24 Chirrido, 28 Golpe Cuerpo, 32 Lanzamiento, 36 Amnesia, 40 Metrónomo, 44 Azote, 48 Tambor, 52 Última Baza · _Huevo_: Doble Filo, Maldición, Fisura, Contraataque, Eructo

**261 Snorlax**: 1 Reciclaje, 1 Antojo, 1 Reserva, 1 Tragar, 1 Chirrido, 1 Lanzamiento, 1 Metrónomo, 1 Azote, 1 Última Baza, 1 Lengüetazo, 1 Placaje, 1 Rizo Defensa, 1 Bloqueo, 12 Bostezo, 16 Mordisco, 20 Descanso, 20 Ronquido, 20 Sonámbulo, 24 Triturar, 28 Golpe Cuerpo, 32 Cuerpo Pesado, 36 Amnesia, 40 Fuerza Equina, 44 Machada, 48 Tambor, 52 Eructo, 56 Gigaimpacto · _Huevo_: Doble Filo, Maldición, Fisura, Contraataque, Bilis

**262 Cottonee**: 1 Absorber, 1 Refuerzo, 3 Viento Feérico, 6 Paralizador, 12 Megaagotar, 15 Hoja Afilada, 18 Desarrollo, 21 Polvo Veneno, 24 Gigadrenado, 27 Encanto, 30 Drenadoras, 33 Esporagodón, 36 Energibola, 39 Día Soleado, 42 Esfuerzo, 45 Rizo Algodón, 48 Rayo Solar · _Huevo_: Cosquillas, Legado, Trapicheo, Abatidoras, Adaptación

**263 Whimsicott**: 1 Tornado, 1 Viento Afín, 1 Fuerza Lunar, 1 Legado, 1 Vendaval, 1 Megaagotar, 1 Hoja Afilada, 1 Desarrollo, 1 Polvo Veneno, 1 Gigadrenado, 1 Encanto, 1 Drenadoras, 1 Esporagodón, 1 Energibola, 1 Día Soleado, 1 Esfuerzo, 1 Rizo Algodón, 1 Rayo Solar, 1 Absorber, 1 Refuerzo, 1 Viento Feérico, 1 Paralizador

**264 Rhyhorn**: 1 Placaje, 1 Agitacola, 5 Antiaéreo, 10 Terratemblor, 15 Cornada, 20 Cara Susto, 25 Pisotón, 30 Pedrada, 35 Taladradora, 40 Derribo, 45 Terremoto, 50 Roca Afilada, 55 Megacuerno, 60 Perforador · _Huevo_: Contraataque, Maldición, Carga Dragón, Cabezazo, Represión Metal, Isoguardia, Pulimento

**265 Rhydon**: 0 Machada, 1 Machada, 1 Placaje, 1 Agitacola, 1 Antiaéreo, 1 Terratemblor, 15 Cornada, 20 Cara Susto, 25 Pisotón, 30 Pedrada, 35 Taladradora, 40 Derribo, 47 Terremoto, 54 Roca Afilada, 61 Megacuerno, 68 Perforador

**266 Rhyperior**: 1 Machada, 1 Placaje, 1 Agitacola, 1 Antiaéreo, 1 Terratemblor, 15 Cornada, 20 Cara Susto, 25 Pisotón, 30 Pedrada, 35 Taladradora, 40 Derribo, 47 Terremoto, 54 Roca Afilada, 61 Megacuerno, 68 Perforador, 75 Romperrocas

**267 Gothita**: 1 Destructor, 1 Confusión, 4 Camaradería, 8 Cosquillas, 12 Psicorrayo, 16 Encanto, 20 Psicocarga, 24 Hipnosis, 28 Llanto Falso, 33 Autosugestión, 36 Psíquico, 40 Camelo, 44 Premonición, 48 Zona Mágica · _Huevo_: Manto Espejo, Mal de Ojo, Pulso Cura, Tormento, Sorpresa

**268 Gothorita**: 1 Destructor, 1 Confusión, 1 Camaradería, 1 Cosquillas, 12 Psicorrayo, 16 Encanto, 20 Psicocarga, 24 Hipnosis, 28 Llanto Falso, 35 Autosugestión, 40 Psíquico, 46 Camelo, 52 Premonición, 58 Zona Mágica

**269 Gothitelle**: 1 Destructor, 1 Confusión, 1 Camaradería, 1 Cosquillas, 12 Psicorrayo, 16 Encanto, 20 Psicocarga, 24 Hipnosis, 28 Llanto Falso, 35 Autosugestión, 40 Psíquico, 48 Camelo, 56 Premonición, 64 Zona Mágica

**270 Solosis**: 1 Protección, 1 Confusión, 4 Recuperación, 8 Esfuerzo, 12 Psicorrayo, 16 Encanto, 20 Psicocarga, 24 Pantalla de Luz, 24 Reflejo, 28 Cambio de Banda, 33 Divide Dolor, 36 Psíquico, 40 Intercambio, 44 Premonición, 48 Zona Extraña · _Huevo_: Impresionar, Rayo Confuso, Armadura Ácida

**271 Duosion**: 1 Protección, 1 Confusión, 1 Recuperación, 1 Esfuerzo, 12 Psicorrayo, 16 Encanto, 20 Psicocarga, 24 Pantalla de Luz, 24 Reflejo, 28 Cambio de Banda, 35 Divide Dolor, 40 Psíquico, 46 Intercambio, 52 Premonición, 58 Zona Extraña

**272 Reuniclus**: 0 Machada, 1 Machada, 1 Protección, 1 Confusión, 1 Recuperación, 1 Esfuerzo, 12 Psicorrayo, 16 Encanto, 20 Psicocarga, 24 Pantalla de Luz, 24 Reflejo, 28 Cambio de Banda, 35 Divide Dolor, 40 Psíquico, 48 Intercambio, 56 Premonición, 64 Zona Extraña

**273 Karrablast**: 1 Picotazo, 1 Malicioso, 4 Corte Furia, 8 Aguante, 12 Falso Tortazo, 16 Bomba Ácida, 20 Golpe Cabeza, 24 Azote, 28 Cara Susto, 32 Tijera X, 36 Danza Espada, 40 Derribo, 44 Zumbido, 48 Doble Filo · _Huevo_: Contraataque, Picadura, Desarme, Cuchillada, Tajo Umbrío

**274 Escavalier**: 1 Aguijón Letal, 1 Aguante, 1 Azote, 1 Cara Susto, 1 Derribo, 1 Doble Filo, 1 Picotazo, 1 Malicioso, 1 Corte Furia, 1 Anticipo, 12 Falso Tortazo, 16 Bomba Ácida, 20 Golpe Cabeza, 24 Inversión, 28 Defensa Férrea, 32 Tijera X, 36 Danza Espada, 40 Cabeza de Hierro, 44 Zumbido, 48 Gigaimpacto, 52 Represión Metal

**275 Shelmet**: 1 Absorber, 1 Protección, 4 Ácido, 8 Maldición, 12 Megaagotar, 16 Estoicismo, 20 Bostezo, 24 Armadura Ácida, 28 Gigadrenado, 32 Cambiadefensa, 36 Golpe Cuerpo, 40 Recuperación, 44 Zumbido, 48 Sacrificio · _Huevo_: Doble Filo, Isoguardia, Telépata, Amago

**276 Accelgor**: 1 Shuriken de Agua, 1 Ácido, 1 Maldición, 1 Bostezo, 1 Armadura Ácida, 1 Cambiadefensa, 1 Golpe Cuerpo, 1 Absorber, 1 Doble Equipo, 1 Bomba Ácida, 1 Ataque Rápido, 12 Megaagotar, 16 Estoicismo, 20 Meteoros, 24 Agilidad, 28 Gigadrenado, 32 Cambiafuerza, 36 Ida y Vuelta, 40 Recuperación, 44 Zumbido, 48 Sacrificio, 52 Tóxico

**277 Elgyem**: 1 Confusión, 1 Gruñido, 6 Sellar, 12 Teletransporte, 18 Psicorrayo, 24 Isofuerza, 24 Isoguardia, 30 Golpe Cabeza, 36 Cabezazo Zen, 43 Recuperación, 48 Paz Mental, 54 Zona Extraña, 60 Psíquico · _Huevo_: Anulación, Impresionar, Autosugestión, Mismo Destino

**278 Beheeyem**: 1 Campo Psíquico, 1 Confusión, 1 Gruñido, 1 Sellar, 1 Teletransporte, 18 Psicorrayo, 24 Isofuerza, 24 Isoguardia, 30 Golpe Cabeza, 36 Cabezazo Zen, 45 Recuperación, 52 Paz Mental, 60 Zona Extraña, 68 Psíquico

**279 Cubchoo**: 1 Nieve Polvo, 1 Gruñido, 3 Aguante, 6 Golpes Furia, 9 Viento Hielo, 12 Camaradería, 15 Salmuera, 18 Vaho Gélido, 21 Cuchillada, 24 Azote, 27 Encanto, 30 Granizo, 33 Saña, 36 Descanso, 39 Ventisca, 42 Frío Polar · _Huevo_: Bostezo, Tajo Umbrío, Puño Certero

**280 Beartic**: 0 Chuzos, 1 Chuzos, 1 Acua Jet, 1 Encanto, 1 Nieve Polvo, 1 Gruñido, 1 Aguante, 1 Golpes Furia, 9 Viento Hielo, 12 Camaradería, 15 Salmuera, 18 Vaho Gélido, 21 Cuchillada, 24 Azote, 27 Contoneo, 30 Granizo, 33 Saña, 36 Descanso, 41 Ventisca, 46 Frío Polar, 51 Fuerza Bruta

**281 Rufflet**: 1 Picotazo, 1 Malicioso, 6 Afilagarras, 12 Ataque Ala, 18 Viento Afín, 24 Cara Susto, 30 Golpe Aéreo, 36 Cuchillada, 42 Remolino, 48 Garra Brutal, 55 Tajo Aéreo, 60 Despejar, 66 Saña, 72 Pájaro Osado

**282 Braviary**: 0 Fuerza Bruta, 1 Fuerza Bruta, 1 Ataque Aéreo, 1 Picotazo, 1 Malicioso, 1 Afilagarras, 1 Ataque Ala, 18 Viento Afín, 24 Cara Susto, 30 Golpe Aéreo, 36 Cuchillada, 42 Remolino, 48 Garra Brutal, 57 Tajo Aéreo, 64 Despejar, 72 Saña, 80 Pájaro Osado

**283 Vullaby**: 1 Tornado, 1 Malicioso, 6 Camelo, 12 Picoteo, 18 Viento Afín, 24 Desarme, 30 Defensa Férrea, 36 Remolino, 42 Tajo Aéreo, 48 Pulso Umbrío, 54 Maquinación, 60 Despejar, 66 Atracción, 72 Pájaro Osado · _Huevo_: Mal de Ojo, Respiro, Tóxico

**284 Mandibuzz**: 0 Ataque Óseo, 1 Ataque Óseo, 1 Ataque Aéreo, 1 Tóxico, 1 Tornado, 1 Malicioso, 1 Camelo, 1 Picoteo, 18 Viento Afín, 24 Desarme, 30 Defensa Férrea, 36 Remolino, 42 Tajo Aéreo, 48 Pulso Umbrío, 57 Maquinación, 64 Despejar, 72 Atracción, 80 Pájaro Osado

**285 Skorupi**: 1 Picotazo Veneno, 1 Malicioso, 3 Afilagarras, 6 Aguijón Letal, 9 Colmillo Veneno, 12 Mordisco, 15 Púas Tóxicas, 18 Picadura, 21 Carga Tóxica, 24 Desarme, 27 Cara Susto, 30 Pin Misil, 33 Tóxico, 36 Tajo Umbrío, 39 Veneno X, 42 Tijera X, 45 Acupresión, 48 Triturar · _Huevo_: Ataque Arena, Cuchillada, Rayo Confuso, Remolino

**286 Drapion**: 1 Colmillo Rayo, 1 Colmillo Hielo, 1 Colmillo Ígneo, 1 Picotazo Veneno, 1 Malicioso, 1 Afilagarras, 1 Aguijón Letal, 9 Colmillo Veneno, 12 Mordisco, 15 Púas Tóxicas, 18 Picadura, 21 Carga Tóxica, 24 Desarme, 27 Cara Susto, 30 Pin Misil, 33 Tóxico, 36 Tajo Umbrío, 39 Veneno X, 44 Tijera X, 49 Acupresión, 54 Triturar

**287 Litwick**: 1 Impresionar, 1 Polución, 4 Ascuas, 8 Reducción, 12 Rayo Confuso, 16 Infortunio, 20 Fuego Fatuo, 24 Giro Fuego, 28 Tinieblas, 32 Maldición, 36 Bola Sombra, 40 Infierno, 44 Sellar, 48 Divide Dolor, 52 Sofoco, 56 Legado · _Huevo_: Armadura Ácida, Niebla, Niebla Clara, Isofuerza

**288 Lampent**: 1 Impresionar, 1 Polución, 1 Ascuas, 1 Reducción, 12 Rayo Confuso, 16 Infortunio, 20 Fuego Fatuo, 24 Giro Fuego, 28 Tinieblas, 32 Maldición, 36 Bola Sombra, 40 Infierno, 46 Sellar, 52 Divide Dolor, 58 Sofoco, 64 Legado

**289 Chandelure**: 1 Rayo Confuso, 1 Infortunio, 1 Fuego Fatuo, 1 Giro Fuego, 1 Tinieblas, 1 Maldición, 1 Bola Sombra, 1 Infierno, 1 Sellar, 1 Divide Dolor, 1 Sofoco, 1 Legado, 1 Impresionar, 1 Polución, 1 Ascuas, 1 Reducción

**290 Inkay**: 1 Picotazo, 1 Placaje, 3 Hipnosis, 6 Constricción, 9 Vendetta, 12 Picoteo, 15 Psicorrayo, 18 Contoneo, 21 Cuchillada, 24 Tajo Umbrío, 27 Psicocorte, 31 Trapicheo, 33 Juego Sucio, 36 Reversión, 39 Fuerza Bruta · _Huevo_: Mismo Destino, Anulación, Acupresión

**291 Malamar**: 1 Inversión, 1 Picotazo, 1 Placaje, 1 Hipnosis, 1 Constricción, 9 Vendetta, 12 Picoteo, 15 Psicorrayo, 18 Contoneo, 21 Cuchillada, 24 Tajo Umbrío, 27 Psicocorte, 33 Trapicheo, 37 Juego Sucio, 42 Reversión, 47 Fuerza Bruta

**292 Sneasel**: 1 Arañazo, 1 Malicioso, 6 Mofa, 12 Ataque Rápido, 18 Garra Metal, 24 Viento Hielo, 30 Golpes Furia, 36 Afilagarras, 42 Paliza, 48 Agilidad, 54 Chirrido, 60 Cuchillada · _Huevo_: Contraataque, Rencor, Mordisco, Sorpresa, Doble Golpe, Esquirla Helada, Amago, Chuzos

**293 Weavile**: 1 Desquite, 1 Buena Baza, 1 Ataque Rápido, 1 Paliza, 1 Agilidad, 1 Cuchillada, 1 Arañazo, 1 Malicioso, 1 Mofa, 1 Esquirla Helada, 18 Garra Metal, 24 Viento Hielo, 30 Golpes Furia, 36 Afilagarras, 42 Lanzamiento, 48 Maquinación, 54 Chirrido, 60 Tajo Umbrío, 66 Pulso Umbrío

**294 Sableye**: 1 Malicioso, 1 Arañazo, 3 Impresionar, 6 Rayo Confuso, 9 Sombra Vil, 12 Sorpresa, 15 Anulación, 18 Detección, 21 Tinieblas, 24 Golpes Furia, 27 Desarme, 30 Último Lugar, 33 Garra Umbría, 36 Mal de Ojo, 39 Joya de Luz, 42 Cabezazo Zen, 45 Bola Sombra, 48 Juego Sucio · _Huevo_: Recuperación, Camelo, Amago, Golpe Bajo, Represión Metal, Tormento

**295 Mawile**: 1 Impresionar, 1 Gruñido, 4 Viento Feérico, 8 Relevo, 12 Mordisco, 16 Reserva, 16 Tragar, 16 Escupir, 20 Golpe Bajo, 24 Defensa Férrea, 28 Triturar, 32 Dulce Aroma, 36 Cabeza de Hierro, 40 Mofa, 44 Llanto Falso, 48 Carantoña · _Huevo_: Poder Pasado, Cosquillas, Atizar, Sísmico, Puño Incremento

**296 Maractus**: 1 Barrera Espinosa, 1 Picotazo, 1 Absorber, 1 Cede Paso, 1 Arraigo, 4 Desarrollo, 8 Megaagotar, 12 Drenadoras, 16 Golpe Bajo, 20 Pin Misil, 24 Gigadrenado, 28 Dulce Aroma, 32 Fotosíntesis, 36 Tormenta Floral, 40 Esporagodón, 44 Día Soleado, 48 Rayo Solar, 52 Acupresión, 56 Danza Pétalo, 60 Rizo Algodón · _Huevo_: Abatidoras, Mazazo

**297 Sigilyph**: 1 Tornado, 1 Confusión, 5 Gravedad, 10 Hipnosis, 15 Aire Afilado, 20 Psicorrayo, 25 Remolino, 30 Masa Cósmica, 35 Tajo Aéreo, 40 Psíquico, 45 Viento Afín, 50 Pantalla de Luz, 50 Reflejo, 55 Ataque Aéreo, 60 Intercambio · _Huevo_: Psicocambio, Poder Pasado, Respiro

**298 Riolu**: 1 Ataque Rápido, 1 Aguante, 4 Amago, 8 Garra Metal, 12 Contraataque, 16 Avivar, 20 Golpe Roca, 24 Maquinación, 28 Chirrido, 32 Anticipo, 36 Palmeo, 40 Danza Espada, 44 Refuerzo, 48 Copión, 52 Sacrificio, 56 Inversión · _Huevo_: Tajo Cruzado, Detección, Mordisco, Telépata, Pat. Salto Alta, Onda Vacío, Puño Bala, Llave Giro, Aullido

**299 Lucario**: 0 Esfera Aural, 1 Esfera Aural, 1 Gota Vital, 1 Avivar, 1 Golpe Roca, 1 Maquinación, 1 Chirrido, 1 Palmeo, 1 Refuerzo, 1 Copión, 1 Sacrificio, 1 Inversión, 1 Ataque Rápido, 1 Detección, 1 Amago, 1 Garra Metal, 12 Contraataque, 16 Aguzar, 20 Puño Incremento, 24 Paz Mental, 28 Eco Metálico, 32 Anticipo, 36 Ataque Óseo, 40 Danza Espada, 44 Pulso Cura, 48 Puño Meteoro, 52 Pulso Dragón, 56 Veloc. Extrema, 60 A Bocajarro

**300 Torkoal**: 1 Polución, 1 Ascuas, 4 Refugio, 8 Giro Rápido, 12 Pantalla de Humo, 16 Niebla Clara, 20 Rueda Fuego, 24 Protección, 28 Humareda, 32 Golpe Cuerpo, 36 Defensa Férrea, 40 Lanzallamas, 44 Maldición, 48 Onda Ígnea, 52 Amnesia, 56 Infierno, 60 Rompecoraza, 64 Estallido · _Huevo_: Bostezo, Fisura, Cabezazo, Azote, Poder Pasado

**301 Mimikyu**: 1 Mazazo, 1 Salpicadura, 1 Impresionar, 1 Arañazo, 1 Copión, 6 Sombra Vil, 12 Doble Equipo, 18 Ojitos Tiernos, 24 Mimético, 30 Afilagarras, 36 Cuchillada, 42 Garra Umbría, 48 Encanto, 54 Carantoña, 60 Divide Dolor · _Huevo_: Rabia, Mismo Destino, Maldición

**302 Cufant**: 1 Placaje, 1 Gruñido, 5 Rodar, 10 Golpe Roca, 15 Terratemblor, 20 Pisotón, 25 Defensa Férrea, 30 Excavar, 35 Fuerza, 40 Cabeza de Hierro, 45 Carantoña, 50 Fuerza Equina, 55 Fuerza Bruta · _Huevo_: Doble Filo, Eructo, Maldición, Atizar, Fisura, Contoneo, Remolino, Rizo Defensa

**303 Copperajah**: 0 Cuerpo Pesado, 1 Cuerpo Pesado, 1 Placaje, 1 Gruñido, 1 Rodar, 1 Golpe Roca, 15 Terratemblor, 20 Pisotón, 25 Defensa Férrea, 30 Excavar, 37 Fuerza, 44 Cabeza de Hierro, 51 Carantoña, 58 Fuerza Equina, 65 Fuerza Bruta

**304 Qwilfish**: 1 Picotazo Veneno, 1 Placaje, 4 Fortaleza, 8 Pistola Agua, 12 Aguijón Letal, 16 Reducción, 20 Púas, 24 Salmuera, 28 Desquite, 32 Pin Misil, 36 Púas Tóxicas, 40 Puya Nociva, 44 Reserva, 44 Escupir, 48 Derribo, 52 Tóxico, 56 Acua Cola, 60 Acupresión, 66 Mismo Destino · _Huevo_: Azote, Niebla, Rayo Burbuja, Supersónico, Impresionar, Acua Jet, Hidropulso, Bomba Ácida

**305 Frillish**: 1 Absorber, 1 Pistola Agua, 4 Picotazo Veneno, 8 Tinieblas, 12 Hidropulso, 16 Danza Lluvia, 20 Infortunio, 24 Salmuera, 28 Recuperación, 32 Bola Sombra, 36 Torbellino, 41 Hidrobomba, 44 Mismo Destino, 48 Salpicar · _Huevo_: Armadura Ácida, Rayo Confuso, Divide Dolor, Neblina, Rayo Burbuja, Absorbefuerza

**306 Jellicent**: 1 Armadura Ácida, 1 Absorber, 1 Pistola Agua, 1 Picotazo Veneno, 1 Tinieblas, 12 Hidropulso, 16 Danza Lluvia, 20 Infortunio, 24 Salmuera, 28 Recuperación, 32 Bola Sombra, 36 Torbellino, 43 Hidrobomba, 48 Mismo Destino, 54 Salpicar

**307 Mareanie**: 1 Picotazo Veneno, 1 Picotazo, 5 Vasta Guardia, 10 Mordisco, 15 Carga Tóxica, 20 Recuperación, 25 Pin Misil, 30 Púas Tóxicas, 35 Hidroariete, 40 Trampa Venenosa, 45 Puya Nociva, 50 Tóxico · _Huevo_: Reserva, Tragar, Escupir, Niebla, Acoso

**308 Toxapex**: 0 Búnker, 1 Búnker, 1 Picotazo Veneno, 1 Picotazo, 1 Vasta Guardia, 1 Mordisco, 15 Carga Tóxica, 20 Recuperación, 25 Pin Misil, 30 Púas Tóxicas, 35 Hidroariete, 42 Trampa Venenosa, 49 Puya Nociva, 56 Tóxico

**309 Cramorant**: 1 Eructo, 1 Picotazo, 1 Reserva, 1 Tragar, 1 Escupir, 7 Pistola Agua, 14 Ataque Furia, 21 Picoteo, 28 Buceo, 35 Pico Taladro, 42 Amnesia, 49 Saña, 56 Hidrobomba · _Huevo_: Despejar, Golpe Aéreo, Danza Pluma, Acua Aro, Respiro

**310 Toxel**: 1 Eructo, 1 Ojos Llorosos, 1 Moflete Estático, 1 Gruñido, 1 Azote, 1 Ácido · _Huevo_: Esfuerzo, Eco Metálico, Puño Incremento

**311 Toxtricity**: 0 Chispa, 1 Chispa, 1 Onda Anómala, 1 Eructo, 1 Ojos Llorosos, 1 Moflete Estático, 1 Gruñido, 1 Azote, 1 Ácido, 1 Impactrueno, 1 Bomba Ácida, 1 Malicioso, 1 Rugido de Guerra, 4 Carga, 8 Onda Voltio, 12 Cara Susto, 16 Mofa, 20 Carga Tóxica, 24 Chirrido, 28 Contoneo, 32 Tóxico, 36 Chispazo, 40 Puya Nociva, 44 Amplificador, 48 Estruendo, 52 Cambio de Marcha

**312 Silicobra**: 1 Constricción, 1 Ataque Arena, 5 Reducción, 10 Giro Vil, 15 Terratemblor, 20 Golpe Cabeza, 25 Deslumbrar, 30 Excavar, 35 Tormenta Arena, 40 Atizar, 45 Enrosque, 50 Bucle Arena · _Huevo_: Carga Dragón, Bofetón Lodo, Última Baza, Eructo, Cola Veneno

**313 Sandaconda**: 1 Cabezazo, 1 Constricción, 1 Ataque Arena, 1 Reducción, 1 Giro Vil, 15 Terratemblor, 20 Golpe Cabeza, 25 Deslumbrar, 30 Excavar, 35 Tormenta Arena, 42 Atizar, 49 Enrosque, 51 Bucle Arena

**314 Hippopotas**: 1 Placaje, 1 Ataque Arena, 4 Mordisco, 8 Bostezo, 12 Bucle Arena, 16 Excavar, 20 Triturar, 24 Tormenta Arena, 28 Derribo, 32 Rugido, 36 Descanso, 40 Terremoto, 44 Doble Filo, 48 Fisura, 52 Relajo · _Huevo_: Reserva, Tragar, Escupir, Maldición, Remolino

**315 Hippowdon**: 1 Colmillo Hielo, 1 Colmillo Ígneo, 1 Colmillo Rayo, 1 Placaje, 1 Ataque Arena, 1 Mordisco, 1 Bostezo, 12 Bucle Arena, 16 Excavar, 20 Triturar, 24 Tormenta Arena, 28 Derribo, 32 Rugido, 38 Descanso, 44 Terremoto, 50 Doble Filo, 56 Fisura, 62 Relajo

**316 Durant**: 1 Corte Furia, 1 Ataque Arena, 4 Agarre, 8 Garra Metal, 12 Paliza, 16 Picadura, 20 Mordisco, 24 Agilidad, 28 Excavar, 32 Tijera X, 36 Triturar, 40 Eco Metálico, 44 Cabeza de Hierro, 48 Danza Amiga, 52 Defensa Férrea, 56 Guillotina · _Huevo_: Estoicismo, Escaramuza, Represión Metal, Acoso, Azote

**317 Heatmor**: 1 Lengüetazo, 1 Placaje, 5 Golpes Furia, 10 Calcinación, 15 Picadura, 20 Reserva, 20 Tragar, 20 Escupir, 25 Cuchillada, 30 Atadura, 35 Látigo Ígneo, 40 Afilagarras, 45 Amnesia, 50 Giro Fuego, 55 Infierno, 60 Envite Ígneo · _Huevo_: Tajo Umbrío, Maldición, Golpe Bajo, Cosquillas, Eructo

**318 Helioptile**: 1 Bofetón Lodo, 1 Agitacola, 4 Destructor, 8 Impactrueno, 12 Ataque Rápido, 16 Carga, 20 Terratemblor, 24 Voltiocambio, 28 Carga Parábola, 32 Onda Trueno, 36 Rayo, 40 Electrificación, 44 Trueno · _Huevo_: Deslumbrar, Carga Dragón, Cola Dragón

**319 Heliolisk**: 1 Onda Anómala, 1 Chispazo, 1 Ataque Rápido, 1 Carga, 1 Terratemblor, 1 Voltiocambio, 1 Carga Parábola, 1 Onda Trueno, 1 Rayo, 1 Electrificación, 1 Trueno, 1 Bofetón Lodo, 1 Agitacola, 1 Destructor, 1 Impactrueno

**320 Hawlucha**: 1 Placaje, 1 Afilagarras, 4 Ataque Ala, 8 Detección, 12 Golpe Aéreo, 16 Otra Vez, 20 Danza Pluma, 24 Sumisión, 28 Bote, 32 Mofa, 36 Respiro, 40 Danza Espada, 44 Plancha Voladora, 48 Pat. Salto Alta, 52 Esfuerzo, 56 Ataque Aéreo · _Huevo_: Danza Amiga, Anticipo, Amago, Despejar, Mal de Ojo, Tajo Cruzado

**321 Trapinch**: 1 Ataque Arena, 1 Impresionar, 4 Aguzar, 8 Mordisco, 12 Bofetón Lodo, 16 Bucle Arena, 20 Terratemblor, 24 Excavar, 28 Triturar, 32 Tormenta Arena, 36 Tierra Viva, 40 Terremoto, 44 Fuerza Bruta, 48 Fisura · _Huevo_: Ataque Rápido, Tornado, Azote, Corte Furia, Picadura, Amago, Escaramuza

**322 Vibrava**: 0 Dragoaliento, 1 Dragoaliento, 1 Aguzar, 1 Terratemblor, 1 Excavar, 1 Triturar, 1 Fuerza Bruta, 1 Fisura, 1 Ataque Arena, 1 Impresionar, 1 Supersónico, 1 Mordisco, 12 Bofetón Lodo, 16 Bucle Arena, 20 Cola Dragón, 24 Chirrido, 28 Zumbido, 32 Tormenta Arena, 38 Tierra Viva, 44 Terremoto, 50 Alboroto, 56 Carga Dragón, 62 Estruendo

**323 Flygon**: 0 Garra Dragón, 1 Garra Dragón, 1 Dragoaliento, 1 Danza Dragón, 1 Amago, 1 Aguzar, 1 Terratemblor, 1 Excavar, 1 Triturar, 1 Fuerza Bruta, 1 Fisura, 1 Ataque Arena, 1 Impresionar, 1 Supersónico, 1 Mordisco, 12 Bofetón Lodo, 16 Bucle Arena, 20 Cola Dragón, 24 Chirrido, 28 Zumbido, 32 Tormenta Arena, 38 Tierra Viva, 44 Terremoto, 52 Alboroto, 60 Carga Dragón, 68 Estruendo

**324 Axew**: 1 Arañazo, 1 Malicioso, 3 Mordisco, 6 Falso Tortazo, 9 Buena Baza, 12 Mofa, 15 Cuchillada, 18 Garra Dragón, 21 Cara Susto, 24 Triturar, 27 Danza Dragón, 30 Golpe Bis, 33 Aguzar, 36 Pulso Dragón, 39 Danza Espada, 42 Enfado, 45 Guillotina, 48 Gigaimpacto · _Huevo_: Contraataque, Tajo Umbrío, Esfuerzo, Fortaleza, Escaramuza, Contraataque

**325 Fraxure**: 1 Arañazo, 1 Malicioso, 1 Mordisco, 1 Falso Tortazo, 9 Buena Baza, 12 Mofa, 15 Cuchillada, 18 Garra Dragón, 21 Cara Susto, 24 Triturar, 27 Danza Dragón, 30 Golpe Bis, 33 Aguzar, 36 Pulso Dragón, 41 Danza Espada, 46 Enfado, 51 Guillotina, 56 Gigaimpacto

**326 Haxorus**: 1 Arañazo, 1 Malicioso, 1 Mordisco, 1 Falso Tortazo, 9 Buena Baza, 12 Mofa, 15 Cuchillada, 18 Garra Dragón, 21 Cara Susto, 24 Triturar, 27 Danza Dragón, 30 Golpe Bis, 33 Aguzar, 36 Pulso Dragón, 41 Danza Espada, 46 Enfado, 53 Guillotina, 60 Gigaimpacto

**327 Yamask**: 1 Impresionar, 1 Protección, 4 Niebla, 8 Tinieblas, 12 Anulación, 16 Fuego Fatuo, 20 Truco Defensa, 24 Infortunio, 28 Mal de Ojo, 32 Rabia, 36 Maldición, 40 Bola Sombra, 44 Pulso Umbrío, 48 Isofuerza, 48 Isoguardia, 52 Mismo Destino · _Huevo_: Legado

**327 Yamask (forma 1)**: 1 Impresionar, 1 Protección, 4 Niebla, 8 Tinieblas, 12 Anulación, 16 Giro Vil, 20 Truco Defensa, 24 Infortunio, 28 Mal de Ojo, 32 Atizar, 36 Maldición, 40 Bola Sombra, 44 Terremoto, 48 Isofuerza, 48 Isoguardia, 52 Mismo Destino · _Huevo_: Legado

**328 Runerigus**: 0 Garra Umbría, 1 Garra Umbría, 1 Cara Susto, 1 Impresionar, 1 Protección, 1 Niebla, 1 Tinieblas, 12 Anulación, 16 Giro Vil, 20 Truco Defensa, 24 Infortunio, 28 Mal de Ojo, 32 Atizar, 38 Maldición, 44 Bola Sombra, 50 Terremoto, 56 Isofuerza, 56 Isoguardia, 62 Mismo Destino

**329 Cofagrigus**: 0 Garra Umbría, 1 Garra Umbría, 1 Cara Susto, 1 Impresionar, 1 Protección, 1 Niebla, 1 Tinieblas, 12 Anulación, 16 Fuego Fatuo, 20 Truco Defensa, 24 Infortunio, 28 Mal de Ojo, 32 Rabia, 38 Maldición, 44 Bola Sombra, 50 Pulso Umbrío, 56 Isofuerza, 56 Isoguardia, 62 Mismo Destino

**330 Honedge**: 1 Placaje, 1 Corte Furia, 4 Sombra Vil, 8 Aligerar, 12 Golpe Aéreo, 16 Eco Metálico, 20 Cuchillada, 24 Tajo Umbrío, 28 Represalia, 32 Defensa Férrea, 36 Cabeza de Hierro, 40 Truco Fuerza, 44 Danza Espada, 48 Espada Santa · _Huevo_: Mismo Destino, Vasta Guardia, Bloqueo

**331 Doublade**: 1 Placaje, 1 Corte Furia, 1 Sombra Vil, 1 Aligerar, 12 Golpe Aéreo, 16 Eco Metálico, 20 Cuchillada, 24 Tajo Umbrío, 28 Represalia, 32 Defensa Férrea, 38 Cabeza de Hierro, 44 Truco Fuerza, 50 Danza Espada, 56 Espada Santa

**332 Aegislash**: 0 Escudo Real, 1 Escudo Real, 1 Testarazo, 1 Golpe Aéreo, 1 Eco Metálico, 1 Cuchillada, 1 Tajo Umbrío, 1 Represalia, 1 Defensa Férrea, 1 Cabeza de Hierro, 1 Truco Fuerza, 1 Danza Espada, 1 Espada Santa, 1 Placaje, 1 Corte Furia, 1 Sombra Vil, 1 Aligerar

**333 Ponyta**: 1 Placaje, 1 Gruñido, 5 Agitacola, 10 Ascuas, 15 Nitrocarga, 20 Agilidad, 25 Rueda Fuego, 30 Pisotón, 35 Giro Fuego, 41 Derribo, 45 Infierno, 50 Llamarada, 55 Envite Ígneo · _Huevo_: Saña, Doble Patada, Hipnosis, Doble Filo, Perforador, Sol Matinal

**333 Ponyta (forma 1)**: 1 Placaje, 1 Gruñido, 5 Agitacola, 10 Confusión, 15 Viento Feérico, 20 Agilidad, 25 Psicorrayo, 30 Pisotón, 35 Pulso Cura, 41 Derribo, 45 Brillo Mágico, 50 Psíquico, 55 Deseo Cura · _Huevo_: Saña, Doble Patada, Hipnosis, Doble Filo, Perforador, Sol Matinal

**334 Rapidash**: 0 Cuerno Certero, 1 Cuerno Certero, 1 Megacuerno, 1 Puya Nociva, 1 Placaje, 1 Ataque Rápido, 1 Gruñido, 1 Agitacola, 1 Ascuas, 15 Nitrocarga, 20 Agilidad, 25 Rueda Fuego, 30 Pisotón, 35 Giro Fuego, 43 Derribo, 49 Infierno, 56 Llamarada, 63 Envite Ígneo

**334 Rapidash (forma 1)**: 0 Psicocorte, 1 Psicocorte, 1 Megacuerno, 1 Placaje, 1 Ataque Rápido, 1 Gruñido, 1 Agitacola, 1 Confusión, 15 Viento Feérico, 20 Agilidad, 25 Psicorrayo, 30 Pisotón, 35 Pulso Cura, 43 Derribo, 49 Brillo Mágico, 56 Psíquico, 63 Deseo Cura

**335 Sinistea**: 1 Impresionar, 1 Refugio, 6 Niebla Aromática, 12 Megaagotar, 18 Protección, 24 Golpe Bajo, 30 Aromaterapia, 36 Gigadrenado, 42 Maquinación, 48 Bola Sombra, 54 Legado, 60 Rompecoraza

**336 Polteageist**: 0 Hora del Té, 1 Hora del Té, 1 Absorbefuerza, 1 Impresionar, 1 Refugio, 1 Niebla Aromática, 1 Megaagotar, 18 Protección, 24 Golpe Bajo, 30 Aromaterapia, 36 Gigadrenado, 42 Maquinación, 48 Bola Sombra, 54 Legado, 60 Rompecoraza, 66 Maldición

**337 Indeedee**: 1 Poder Reserva, 1 Camaradería, 5 Otra Vez, 10 Voz Cautivadora, 15 Psicorrayo, 20 Refuerzo, 25 Cede Paso, 30 Aromaterapia, 35 Psíquico, 40 Paz Mental, 45 Isofuerza, 50 Campo Psíquico, 55 Última Baza · _Huevo_: Autosugestión, Sorpresa, Paranormal

**338 Phantump**: 1 Impresionar, 1 Placaje, 4 Punzada Rama, 8 Drenadoras, 12 Rayo Confuso, 16 Fuego Fatuo, 20 Infortunio, 24 Desarrollo, 28 Asta Drenaje, 32 Maldición, 36 Golpe Fantasma, 40 Arraigo, 44 Mazazo, 48 Mismo Destino, 52 Condena Silvana · _Huevo_: Rabia, Golpe Bajo, Anulación

**339 Trevenant**: 0 Garra Umbría, 1 Garra Umbría, 1 Impresionar, 1 Placaje, 1 Punzada Rama, 1 Drenadoras, 12 Rayo Confuso, 16 Fuego Fatuo, 20 Infortunio, 24 Desarrollo, 28 Asta Drenaje, 32 Maldición, 36 Golpe Fantasma, 40 Arraigo, 44 Mazazo, 48 Mismo Destino, 52 Condena Silvana

**340 Morelull**: 1 Absorber, 1 Impresionar, 4 Rayo Confuso, 8 Arraigo, 12 Megaagotar, 16 Somnífero, 20 Luz Lunar, 25 Absorbefuerza, 28 Gigadrenado, 32 Brillo Mágico, 36 Espora, 40 Fuerza Lunar, 44 Comesueños · _Huevo_: Polvo Veneno, Paralizador, Desarrollo, Drenadoras

**341 Shiinotic**: 1 Absorber, 1 Impresionar, 1 Rayo Confuso, 1 Arraigo, 12 Megaagotar, 16 Somnífero, 20 Luz Lunar, 27 Absorbefuerza, 32 Gigadrenado, 38 Brillo Mágico, 44 Espora, 50 Fuerza Lunar, 56 Comesueños

**342 Oranguru**: 1 Confusión, 1 Mofa, 5 Cede Paso, 10 Paz Mental, 15 Poder Reserva, 20 Autosugestión, 25 Último Lugar, 30 Maquinación, 35 Cabezazo Zen, 40 Espacio Raro, 45 Psíquico, 50 Mandato, 55 Juego Sucio, 60 Premonición · _Huevo_: Paranormal, Bostezo, Última Baza, Comesueños

**343 Passimian**: 1 Placaje, 1 Malicioso, 5 Golpe Roca, 10 Foco Energía, 15 Paliza, 20 Cara Susto, 25 Derribo, 30 Lanzamiento, 35 Corpulencia, 40 Saña, 45 Doble Filo, 50 A Bocajarro, 55 Inversión, 60 Gigaimpacto · _Huevo_: Sísmico, Llave Vital, Anticipo, Ataque Rápido, Amago, Contraataque, Desarme

**344 Morpeko**: 1 Impactrueno, 1 Agitacola, 5 Malicioso, 10 Chulería, 15 Ataque Rápido, 20 Camelo, 25 Mordisco, 30 Chispa, 35 Tormento, 40 Agilidad, 45 Semilladora, 50 Triturar, 55 Rueda Aural, 60 Saña · _Huevo_: Contoneo, Superdiente, Carga, Cosquillas, Giro Rápido, Último Lugar, Última Palabra, Sorpresa

**345 Falinks**: 1 Placaje, 1 Protección, 5 Golpe Roca, 10 Foco Energía, 15 Golpe Cabeza, 20 Corpulencia, 25 Aguante, 30 Inversión, 35 Escaramuza, 40 Bastión Final, 45 Defensa Férrea, 50 A Bocajarro, 55 Megacuerno, 60 Contraataque

**346 Drampa**: 1 Camaradería, 1 Eco Voz, 5 Ciclón, 10 Protección, 15 Deslumbrar, 20 Velo Sagrado, 25 Dragoaliento, 30 Paranormal, 35 Pulso Dragón, 40 Pantalla de Luz, 45 Vuelo, 50 Vozarrón, 55 Enfado · _Huevo_: Carga Dragón, Neblina, Cosquillas

**347 Turtonator**: 1 Polución, 1 Placaje, 4 Ascuas, 8 Protección, 12 Aguante, 16 Azote, 20 Calcinación, 24 Defensa Férrea, 28 Pulso Dragón, 32 Golpe Cuerpo, 36 Lanzallamas, 40 Coraza Trampa, 44 Rompecoraza, 48 Sofoco, 52 Explosión · _Huevo_: Vasta Guardia, Testarazo, Giro Rápido, Maldición

**348 Togedemaru**: 1 Moflete Estático, 1 Placaje, 5 Rizo Defensa, 10 Carga, 15 Impactrueno, 20 Aguijón Letal, 25 Chispa, 30 Pin Misil, 35 Levitón, 40 Electropunzada, 45 Chispazo, 50 Campo Eléctrico, 55 Voltio Cruel, 60 Barrera Espinosa · _Huevo_: Presente, Deseo, Sorpresa, Cosquillas, Azote, Voz Cautivadora

**349 Snom**: 1 Nieve Polvo, 1 Estoicismo · _Huevo_: Viento Feérico, Manto Espejo, Picadura

**350 Frosmoth**: 0 Viento Hielo, 1 Viento Hielo, 1 Nieve Polvo, 1 Estoicismo, 1 Refuerzo, 1 Atracción, 4 Paralizador, 8 Acoso, 12 Neblina, 16 Despejar, 21 Danza Pluma, 24 Rayo Aurora, 28 Granizo, 32 Zumbido, 36 Velo Aurora, 40 Ventisca, 44 Viento Afín, 48 Vasta Guardia, 52 Danza Aleteo

**351 Clobbopus**: 1 Golpe Roca, 1 Malicioso, 5 Amago, 10 Atadura, 15 Detección, 20 Demolición, 25 Corpulencia, 30 Sumisión, 35 Mofa, 40 Inversión, 45 Fuerza Bruta · _Huevo_: Divide Dolor, Empapar, Golpe Bajo, Llave Giro, Sísmico, Puño Incremento

**352 Grapploct**: 0 Octopresa, 1 Octopresa, 1 Pulpocañón, 1 Golpe Roca, 1 Malicioso, 1 Amago, 1 Atadura, 15 Detección, 20 Demolición, 25 Corpulencia, 30 Sumisión, 35 Mofa, 40 Inversión, 45 Fuerza Bruta, 50 Reversión

**353 Pincurchin**: 1 Picotazo, 1 Impactrueno, 5 Pistola Agua, 10 Carga, 15 Ataque Furia, 20 Chispa, 25 Rayo Burbuja, 30 Recuperación, 35 Maldición, 40 Campo Eléctrico, 45 Puya Nociva, 50 Electropunzada, 55 Acupresión, 60 Chispazo · _Huevo_: Legado, Golpe Bajo

**354 Mantyke**: 1 Placaje, 1 Pistola Agua, 4 Supersónico, 8 Ataque Ala, 12 Hidropulso, 16 Vasta Guardia, 20 Agilidad, 24 Rayo Burbuja, 28 Golpe Cabeza, 32 Tajo Aéreo, 36 Acua Aro, 40 Bote, 44 Derribo, 48 Hidrobomba · _Huevo_: Ciclón, Niebla, Atizar, Manto Espejo, Salpicadura, Viento Afín, Rayo Confuso

**355 Mantine**: 1 Psicorrayo, 1 Semilladora, 1 Respiro, 1 Placaje, 1 Pistola Agua, 1 Supersónico, 1 Ataque Ala, 12 Hidropulso, 16 Vasta Guardia, 20 Agilidad, 24 Rayo Burbuja, 28 Golpe Cabeza, 32 Tajo Aéreo, 36 Acua Aro, 40 Bote, 44 Derribo, 48 Hidrobomba · _Huevo_: Ciclón, Niebla, Atizar, Manto Espejo, Salpicadura, Viento Afín, Rayo Confuso

**356 Wailmer**: 1 Salpicadura, 3 Gruñido, 6 Impresionar, 12 Pistola Agua, 15 Neblina, 18 Hidropulso, 21 Cuerpo Pesado, 24 Salmuera, 27 Torbellino, 30 Buceo, 33 Bote, 36 Golpe Cuerpo, 39 Descanso, 42 Amnesia, 45 Hidrobomba, 48 Salpicar · _Huevo_: Doble Filo, Saña, Maldición, Fisura, Cosquillas, Rizo Defensa, Rodar, Acua Aro, Empapar

**357 Wailord**: 1 Empapar, 1 Rugido de Guerra, 1 Salpicadura, 1 Gruñido, 1 Impresionar, 1 Pistola Agua, 15 Neblina, 18 Hidropulso, 21 Cuerpo Pesado, 24 Salmuera, 27 Torbellino, 30 Buceo, 33 Bote, 36 Golpe Cuerpo, 39 Descanso, 44 Amnesia, 49 Hidrobomba, 54 Salpicar

**358 Bergmite**: 1 Giro Rápido, 1 Fortaleza, 3 Placaje, 6 Nieve Polvo, 9 Maldición, 12 Viento Hielo, 15 Protección, 18 Alud, 21 Mordisco, 24 Colmillo Hielo, 27 Defensa Férrea, 30 Recuperación, 33 Triturar, 36 Derribo, 39 Ventisca, 42 Doble Filo · _Huevo_: Neblina, Manto Espejo, Velo Aurora

**359 Avalugg**: 0 Golpe Cuerpo, 1 Golpe Cuerpo, 1 Vasta Guardia, 1 Giro Rápido, 1 Fortaleza, 1 Placaje, 1 Nieve Polvo, 9 Maldición, 12 Viento Hielo, 15 Protección, 18 Alud, 21 Mordisco, 24 Colmillo Hielo, 27 Defensa Férrea, 30 Recuperación, 33 Triturar, 36 Derribo, 41 Ventisca, 46 Doble Filo, 51 Cabezazo

**360 Dhelmise**: 1 Absorber, 1 Giro Rápido, 4 Impresionar, 8 Constricción, 12 Megaagotar, 16 Desarrollo, 20 Giro Bola, 24 Trapicheo, 28 Gigadrenado, 32 Torbellino, 36 Cuerpo Pesado, 40 Atizar, 44 Bola Sombra, 48 Eco Metálico, 52 Anclaje, 56 Energibola, 60 Golpe Fantasma, 64 Latigazo

**361 Lapras**: 1 Gruñido, 1 Pistola Agua, 5 Canto, 10 Neblina, 15 Gota Vital, 20 Esquirla Helada, 25 Rayo Confuso, 30 Hidropulso, 35 Salmuera, 40 Golpe Cuerpo, 45 Rayo Hielo, 50 Danza Lluvia, 55 Hidrobomba, 60 Canto Mortal, 65 Frío Polar · _Huevo_: Cosquillas, Maldición, Perforador, Poder Pasado, Fisura, Liofilización, Aria Burbuja

**362 Lunatone**: 1 Fuerza Lunar, 1 Luz Lunar, 1 Placaje, 1 Fortaleza, 1 Confusión, 1 Lanzarrocas, 5 Hipnosis, 10 Pulimento, 15 Avalancha, 20 Psicocarga, 25 Masa Cósmica, 30 Psíquico, 35 Roca Afilada, 40 Premonición, 45 Zona Mágica, 50 Explosión

**363 Solrock**: 1 Envite Ígneo, 1 Sol Matinal, 1 Placaje, 1 Fortaleza, 1 Confusión, 1 Lanzarrocas, 5 Hipnosis, 10 Pulimento, 15 Avalancha, 20 Cabezazo Zen, 25 Masa Cósmica, 30 Psíquico, 35 Roca Afilada, 40 Rayo Solar, 45 Zona Extraña, 50 Explosión

**364 Mime Jr.**: 1 Destructor, 1 Copión, 4 Relevo, 8 Otra Vez, 12 Confusión, 16 Imitación, 20 Protección, 24 Reciclaje, 28 Psicorrayo, 32 Mimético, 36 Pantalla de Luz, 36 Reflejo, 36 Velo Sagrado, 40 Golpe Bajo, 44 Brillo Mágico, 48 Psíquico, 52 Danza Caos · _Huevo_: Hipnosis, Sorpresa, Rayo Confuso, Isofuerza, Cosquillas

**365 Mr. Mime**: 1 Anticipo, 1 Vasta Guardia, 1 Cambiafuerza, 1 Cambiadefensa, 1 Destructor, 1 Copión, 1 Relevo, 1 Otra Vez, 12 Confusión, 16 Imitación, 20 Protección, 24 Reciclaje, 28 Psicorrayo, 32 Mimético, 36 Pantalla de Luz, 36 Reflejo, 36 Velo Sagrado, 40 Golpe Bajo, 44 Brillo Mágico, 48 Psíquico, 52 Danza Caos · _Huevo_: Hipnosis, Sorpresa, Rayo Confuso, Isofuerza, Cosquillas

**365 Mr. Mime (forma 1)**: 1 Copión, 1 Otra Vez, 1 Imitación, 1 Protección, 1 Reciclaje, 1 Mimético, 1 Pantalla de Luz, 1 Reflejo, 1 Velo Sagrado, 1 Brillo Mágico, 1 Campo de Niebla, 1 Destructor, 1 Giro Rápido, 1 Relevo, 1 Esquirla Helada, 12 Confusión, 16 Cambio de Banda, 20 Viento Hielo, 24 Doble Patada, 28 Psicorrayo, 32 Hipnosis, 36 Manto Espejo, 40 Golpe Bajo, 44 Liofilización, 48 Psíquico, 52 Danza Caos · _Huevo_: Sorpresa, Rayo Confuso, Isofuerza, Cosquillas

**366 Mr. Rime**: 1 Llanto Falso, 1 Relajo, 1 Cede Paso, 1 Bloqueo, 1 Copión, 1 Otra Vez, 1 Imitación, 1 Protección, 1 Reciclaje, 1 Mimético, 1 Pantalla de Luz, 1 Reflejo, 1 Velo Sagrado, 1 Brillo Mágico, 1 Campo de Niebla, 1 Destructor, 1 Giro Rápido, 1 Relevo, 1 Esquirla Helada, 12 Confusión, 16 Cambio de Banda, 20 Viento Hielo, 24 Doble Patada, 28 Psicorrayo, 32 Hipnosis, 36 Manto Espejo, 40 Golpe Bajo, 44 Liofilización, 48 Psíquico, 52 Danza Caos

**367 Darumaka**: 1 Ascuas, 1 Placaje, 4 Mofa, 8 Mordisco, 12 Calcinación, 16 Avivar, 20 Colmillo Ígneo, 24 Golpe Cabeza, 28 Puño Fuego, 32 Alboroto, 36 Tambor, 40 Envite Ígneo, 44 Saña, 48 Fuerza Bruta · _Huevo_: Puño Certero, Machada, Derribo, Rueda Fuego, Bostezo, Paranormal

**367 Darumaka (forma 1)**: 1 Nieve Polvo, 1 Placaje, 4 Mofa, 8 Mordisco, 12 Alud, 16 Avivar, 20 Colmillo Hielo, 24 Golpe Cabeza, 28 Puño Hielo, 32 Alboroto, 36 Tambor, 40 Ventisca, 44 Saña, 48 Fuerza Bruta · _Huevo_: Puño Certero, Machada, Derribo, Rueda Fuego, Bostezo, Liofilización, Calcinación, Puño Incremento

**368 Darmanitan**: 0 Machada, 1 Machada, 1 Ascuas, 1 Placaje, 1 Mofa, 1 Mordisco, 12 Calcinación, 16 Avivar, 20 Colmillo Ígneo, 24 Golpe Cabeza, 28 Puño Fuego, 32 Alboroto, 38 Tambor, 44 Envite Ígneo, 50 Saña, 56 Fuerza Bruta

**368 Darmanitan (forma 2)**: 0 Chuzos, 1 Chuzos, 1 Nieve Polvo, 1 Placaje, 1 Mofa, 1 Mordisco, 12 Alud, 16 Avivar, 20 Colmillo Hielo, 24 Golpe Cabeza, 28 Puño Hielo, 32 Alboroto, 38 Tambor, 44 Ventisca, 50 Saña, 56 Fuerza Bruta

**368 Darmanitan (forma 3)**: 0 Chuzos, 1 Chuzos, 1 Nieve Polvo, 1 Placaje, 1 Mofa, 1 Mordisco, 12 Alud, 16 Avivar, 20 Colmillo Hielo, 24 Golpe Cabeza, 28 Puño Hielo, 32 Alboroto, 38 Tambor, 44 Ventisca, 50 Saña, 56 Fuerza Bruta

**369 Stonjourner**: 1 Lanzarrocas, 1 Bloqueo, 6 Pulimento, 12 Tumba Rocas, 18 Gravedad, 24 Pisotón, 30 Trampa Rocas, 36 Avalancha, 42 Golpe Cuerpo, 48 Vasta Guardia, 54 Cuerpo Pesado, 60 Roca Afilada, 66 Megapatada · _Huevo_: Maldición, Poder Pasado

**370 Eiscue**: 1 Nieve Polvo, 1 Placaje, 6 Neblina, 12 Meteorobola, 18 Viento Hielo, 24 Golpe Cabeza, 30 Amnesia, 36 Liofilización, 42 Granizo, 48 Velo Aurora, 54 Surf, 60 Ventisca · _Huevo_: Empapar, Acua Aro, Tambor, Doble Filo, Chuzos, Testarazo

**371 Duraludon**: 1 Garra Metal, 1 Malicioso, 6 Golpe Roca, 12 Afilagarras, 18 Eco Metálico, 24 Vasto Impacto, 30 Cola Dragón, 36 Defensa Férrea, 42 Aguzar, 48 Garra Dragón, 54 Cañón Resplandor, 60 Represión Metal, 66 Hiperrayo · _Huevo_: Cuchillada, Tajo Umbrío, Manto Espejo

**372 Rotom**: 1 Impresionar, 1 Doble Equipo, 5 Impactrueno, 10 Rayo Confuso, 15 Carga, 20 Bola Voltio, 25 Onda Trueno, 30 Onda Voltio, 35 Infortunio, 40 Sustituto, 45 Truco, 50 Chispazo, 55 Alboroto

**373 Ditto**: 1 Transformación

**374 Dracozolt**: 1 Placaje, 1 Impactrueno, 7 Carga, 14 Golpe Aéreo, 21 Poder Pasado, 28 Picoteo, 35 Cola Dragón, 42 Pisotón, 49 Atizar, 56 Chispazo, 63 Electropico, 70 Pulso Dragón, 77 Carga Dragón

**375 Arctozolt**: 1 Nieve Polvo, 1 Impactrueno, 7 Carga, 14 Eco Voz, 21 Poder Pasado, 28 Picoteo, 35 Alud, 42 Liofilización, 49 Atizar, 56 Chispazo, 63 Electropico, 70 Chuzos, 77 Ventisca

**376 Dracovish**: 1 Placaje, 1 Pistola Agua, 7 Protección, 14 Giro Vil, 21 Poder Pasado, 28 Mordisco, 35 Dragoaliento, 42 Pisotón, 49 Superdiente, 56 Triturar, 63 Branquibocado, 70 Pulso Dragón, 77 Carga Dragón

**377 Arctovish**: 1 Nieve Polvo, 1 Pistola Agua, 7 Protección, 14 Viento Hielo, 21 Poder Pasado, 28 Mordisco, 35 Velo Aurora, 42 Liofilización, 49 Superdiente, 56 Triturar, 63 Branquibocado, 70 Chuzos, 77 Ventisca

**378 Charmander**: 1 Arañazo, 1 Gruñido, 4 Ascuas, 8 Pantalla de Humo, 12 Dragoaliento, 17 Colmillo Ígneo, 20 Cuchillada, 24 Lanzallamas, 28 Cara Susto, 32 Giro Fuego, 36 Infierno, 40 Envite Ígneo · _Huevo_: Tambor, Poder Pasado, Mordisco, Carga Dragón, Garra Metal, Contraataque, Ataque Ala, Cola Dragón

**379 Charmeleon**: 1 Arañazo, 1 Gruñido, 1 Ascuas, 1 Pantalla de Humo, 12 Dragoaliento, 19 Colmillo Ígneo, 24 Cuchillada, 30 Lanzallamas, 37 Cara Susto, 42 Giro Fuego, 48 Infierno, 54 Envite Ígneo

**380 Charizard**: 0 Tajo Aéreo, 1 Tajo Aéreo, 1 Garra Dragón, 1 Onda Ígnea, 1 Arañazo, 1 Gruñido, 1 Ascuas, 1 Pantalla de Humo, 12 Dragoaliento, 19 Colmillo Ígneo, 24 Cuchillada, 30 Lanzallamas, 39 Cara Susto, 46 Giro Fuego, 54 Infierno, 62 Envite Ígneo

**381 Código Cero**: 1 Placaje, 1 Sellar, 5 Golpe Aéreo, 10 Cara Susto, 15 Doble Golpe, 20 Eco Metálico, 25 Garra Brutal, 30 Tajo Aéreo, 35 Triataque, 40 Tijera X, 45 Cabeza de Hierro, 50 Derribo, 55 Doble Filo

**382 Silvally**: 0 Multiataque, 1 Multiataque, 1 Explosión, 1 Colmillo Rayo, 1 Colmillo Hielo, 1 Colmillo Ígneo, 1 Colmillo Veneno, 1 Sellar, 1 Cabeza de Hierro, 1 Placaje, 1 Mordisco, 1 Golpe Aéreo, 1 Cara Susto, 15 Doble Golpe, 20 Eco Metálico, 25 Garra Brutal, 30 Tajo Aéreo, 35 Triataque, 40 Tijera X, 45 Triturar, 50 Derribo, 55 Doble Filo, 60 Última Palabra

**383 Larvitar**: 1 Placaje, 1 Malicioso, 3 Lanzarrocas, 6 Vendetta, 9 Mordisco, 12 Cara Susto, 15 Avalancha, 18 Pataleta, 21 Chirrido, 24 Pulso Umbrío, 27 Triturar, 31 Terremoto, 33 Roca Afilada, 36 Saña, 39 Tormenta Arena, 42 Hiperrayo · _Huevo_: Pisotón, Poder Pasado, Maldición

**384 Pupitar**: 0 Defensa Férrea, 1 Defensa Férrea, 1 Placaje, 1 Malicioso, 1 Lanzarrocas, 1 Vendetta, 9 Mordisco, 12 Cara Susto, 15 Avalancha, 18 Pataleta, 21 Chirrido, 24 Pulso Umbrío, 27 Triturar, 33 Terremoto, 37 Roca Afilada, 42 Saña, 47 Tormenta Arena, 52 Hiperrayo

**385 Tyranitar**: 1 Defensa Férrea, 1 Colmillo Rayo, 1 Colmillo Hielo, 1 Colmillo Ígneo, 1 Placaje, 1 Malicioso, 1 Lanzarrocas, 1 Vendetta, 9 Mordisco, 12 Cara Susto, 15 Avalancha, 18 Pataleta, 21 Chirrido, 24 Pulso Umbrío, 27 Triturar, 33 Terremoto, 37 Roca Afilada, 42 Saña, 47 Tormenta Arena, 52 Hiperrayo, 59 Gigaimpacto

**386 Deino**: 1 Placaje, 1 Foco Energía, 4 Dragoaliento, 8 Mordisco, 12 Rugido, 16 Buena Baza, 20 Golpe Cabeza, 24 Avivar, 28 Atizar, 32 Triturar, 36 Cara Susto, 40 Pulso Dragón, 44 Golpe Cuerpo, 48 Vozarrón, 52 Carga Dragón, 56 Maquinación, 60 Enfado · _Huevo_: Doble Golpe, Impresionar, Testarazo, Eructo

**387 Zweilous**: 1 Placaje, 1 Doble Golpe, 1 Foco Energía, 1 Dragoaliento, 1 Mordisco, 12 Rugido, 16 Buena Baza, 20 Golpe Cabeza, 24 Avivar, 28 Atizar, 32 Triturar, 36 Cara Susto, 40 Pulso Dragón, 44 Golpe Cuerpo, 48 Vozarrón, 54 Carga Dragón, 60 Maquinación, 66 Enfado

**388 Hydreigon**: 1 Placaje, 1 Doble Golpe, 1 Triataque, 1 Foco Energía, 1 Dragoaliento, 1 Mordisco, 12 Rugido, 16 Buena Baza, 20 Golpe Cabeza, 24 Avivar, 28 Atizar, 32 Triturar, 36 Cara Susto, 40 Pulso Dragón, 44 Golpe Cuerpo, 48 Vozarrón, 54 Carga Dragón, 60 Maquinación, 68 Enfado, 76 Hiperrayo

**389 Goomy**: 1 Absorber, 1 Placaje, 5 Pistola Agua, 10 Dragoaliento, 15 Protección, 20 Azote, 25 Hidropulso, 30 Danza Lluvia, 35 Pulso Dragón, 41 Maldición, 45 Golpe Cuerpo, 50 Agua Lodosa · _Huevo_: Contraataque, Gota Vital

**390 Sliggoo**: 0 Bomba Ácida, 1 Bomba Ácida, 1 Absorber, 1 Placaje, 1 Pistola Agua, 1 Dragoaliento, 15 Protección, 20 Azote, 25 Hidropulso, 30 Danza Lluvia, 35 Pulso Dragón, 43 Maldición, 49 Golpe Cuerpo, 56 Agua Lodosa

**391 Goodra**: 0 Acua Cola, 1 Acua Cola, 1 Bomba Ácida, 1 Cola Veneno, 1 Ojos Llorosos, 1 Amago, 1 Absorber, 1 Placaje, 1 Pistola Agua, 1 Dragoaliento, 15 Protección, 20 Azote, 25 Hidropulso, 30 Danza Lluvia, 35 Pulso Dragón, 43 Maldición, 49 Golpe Cuerpo, 58 Agua Lodosa, 67 Latigazo

**392 Jangmo-o**: 1 Placaje, 1 Malicioso, 4 Protección, 8 Cola Dragón, 12 Cara Susto, 16 Golpe Cabeza, 20 Avivar, 24 Chirrido, 28 Defensa Férrea, 32 Garra Dragón, 36 Rugido de Guerra, 40 Danza Dragón, 44 Enfado · _Huevo_: Contraataque, Dragoaliento, Puño Certero

**393 Hakamo-o**: 1 Aligerar, 1 Placaje, 1 Malicioso, 1 Protección, 1 Cola Dragón, 12 Cara Susto, 16 Golpe Cabeza, 20 Avivar, 24 Chirrido, 28 Defensa Férrea, 32 Garra Dragón, 38 Rugido de Guerra, 44 Danza Dragón, 50 Enfado, 56 A Bocajarro

**394 Kommo-o**: 0 Fragor Escamas, 1 Fragor Escamas, 1 Tambor, 1 Aligerar, 1 Placaje, 1 Malicioso, 1 Protección, 1 Cola Dragón, 12 Cara Susto, 16 Golpe Cabeza, 20 Avivar, 24 Chirrido, 28 Defensa Férrea, 32 Garra Dragón, 38 Rugido de Guerra, 44 Danza Dragón, 52 Enfado, 60 A Bocajarro, 68 Estruendo Escama, 76 Estruendo

**395 Dreepy**: 1 Impresionar, 1 Acoso, 1 Ataque Rápido, 1 Mordisco · _Huevo_: Maldición, Rabia, Rayo Confuso, Doble Equipo, Anulación, Cola Dragón, Golpe Bajo

**396 Drakloak**: 0 Pulso Dragón, 1 Pulso Dragón, 1 Impresionar, 1 Acoso, 1 Ataque Rápido, 1 Mordisco, 6 Fijar Blanco, 12 Buena Baza, 18 Infortunio, 24 Agilidad, 30 Doble Golpe, 36 Ida y Vuelta, 42 Danza Dragón, 48 Golpe Fantasma, 54 Derribo, 61 Carga Dragón, 66 Doble Filo, 72 Última Baza

**397 Dragapult**: 0 Dracoflechas, 1 Dracoflechas, 1 Dragoaliento, 1 Golpe Bajo, 1 Impresionar, 1 Acoso, 1 Ataque Rápido, 1 Mordisco, 6 Fijar Blanco, 12 Buena Baza, 18 Infortunio, 24 Agilidad, 30 Doble Golpe, 36 Ida y Vuelta, 42 Danza Dragón, 48 Golpe Fantasma, 54 Derribo, 63 Carga Dragón, 70 Doble Filo, 78 Última Baza

**398 Zacian**: 1 Espada Santa, 1 Anticipo, 1 Garra Metal, 1 Aullido, 1 Ataque Rápido, 1 Mordisco, 11 Cuchillada, 22 Danza Espada, 33 Cabeza de Hierro, 44 Aguzar, 55 Triturar, 66 Fuerza Lunar, 77 A Bocajarro, 88 Gigaimpacto

**399 Zamazenta**: 1 Represión Metal, 1 Vasta Guardia, 1 Garra Metal, 1 Aullido, 1 Ataque Rápido, 1 Mordisco, 11 Cuchillada, 22 Defensa Férrea, 33 Cabeza de Hierro, 44 Aguzar, 55 Triturar, 66 Fuerza Lunar, 77 A Bocajarro, 88 Gigaimpacto

**400 Eternatus**: 1 Cola Veneno, 1 Rayo Confuso, 1 Cola Dragón, 1 Agilidad, 8 Tóxico, 16 Carga Tóxica, 24 Danza Dragón, 32 Veneno X, 40 Pulso Dragón, 48 Lanzallamas, 56 Cañón Dinamax, 64 Masa Cósmica, 72 Recuperación, 80 Hiperrayo, 88 Rayo Infinito

## 5. Todos los Pokémon que existen en el juego (v1.3.2, con DLC)

Los que no son de Galar solo llegan con los DLC o por HOME. Para el randomizador: si se quiere la v1.0.0 sin DLC, quedarse con los que tienen número de Galar (§ 3).

| Nac. | Pokémon | Forma | Tipos | Total | Galar | Armadura | Corona |
|---|---|---|---|---|---|---|---|
| 1 | Bulbasaur |  | Planta/Veneno | 318 |  | 68 |  |
| 2 | Ivysaur |  | Planta/Veneno | 405 |  | 69 |  |
| 3 | Venusaur |  | Planta/Veneno | 525 |  | 70 |  |
| 4 | Charmander |  | Fuego | 309 | 378 |  |  |
| 5 | Charmeleon |  | Fuego | 405 | 379 |  |  |
| 6 | Charizard |  | Fuego/Volador | 534 | 380 |  |  |
| 7 | Squirtle |  | Agua | 314 |  | 71 |  |
| 8 | Wartortle |  | Agua | 405 |  | 72 |  |
| 9 | Blastoise |  | Agua | 530 |  | 73 |  |
| 10 | Caterpie |  | Bicho | 195 | 13 |  |  |
| 11 | Metapod |  | Bicho | 205 | 14 |  |  |
| 12 | Butterfree |  | Bicho/Volador | 395 | 15 |  |  |
| 25 | Pikachu |  | Eléctrico | 320 | 194 | 85 |  |
| 25 | Pikachu | 1 | Eléctrico | 320 | 194 | 85 |  |
| 25 | Pikachu | 2 | Eléctrico | 320 | 194 | 85 |  |
| 25 | Pikachu | 3 | Eléctrico | 320 | 194 | 85 |  |
| 25 | Pikachu | 4 | Eléctrico | 320 | 194 | 85 |  |
| 25 | Pikachu | 5 | Eléctrico | 320 | 194 | 85 |  |
| 25 | Pikachu | 6 | Eléctrico | 320 | 194 | 85 |  |
| 25 | Pikachu | 7 | Eléctrico | 320 | 194 | 85 |  |
| 25 | Pikachu | 9 | Eléctrico | 320 | 194 | 85 |  |
| 26 | Raichu |  | Eléctrico | 485 | 195 | 86 |  |
| 26 | Raichu | 1 | Eléctrico/Psíquico | 485 | 195 | 86 |  |
| 27 | Sandshrew |  | Tierra | 300 |  | 168 |  |
| 27 | Sandshrew | 1 | Hielo/Acero | 300 |  | 168 |  |
| 28 | Sandslash |  | Tierra | 450 |  | 169 |  |
| 28 | Sandslash | 1 | Hielo/Acero | 450 |  | 169 |  |
| 29 | Nidoran♀ |  | Veneno | 275 |  |  | 65 |
| 30 | Nidorina |  | Veneno | 365 |  |  | 66 |
| 31 | Nidoqueen |  | Veneno/Tierra | 505 |  |  | 67 |
| 32 | Nidoran♂ |  | Veneno | 273 |  |  | 68 |
| 33 | Nidorino |  | Veneno | 365 |  |  | 69 |
| 34 | Nidoking |  | Veneno/Tierra | 505 |  |  | 70 |
| 35 | Clefairy |  | Hada | 323 | 255 |  | 44 |
| 36 | Clefable |  | Hada | 483 | 256 |  | 45 |
| 37 | Vulpix |  | Fuego | 299 | 68 |  |  |
| 37 | Vulpix | 1 | Hielo | 299 | 68 |  |  |
| 38 | Ninetales |  | Fuego | 505 | 69 |  |  |
| 38 | Ninetales | 1 | Hielo/Hada | 505 | 69 |  |  |
| 39 | Jigglypuff |  | Normal/Hada | 270 |  | 12 |  |
| 40 | Wigglytuff |  | Normal/Hada | 435 |  | 13 |  |
| 41 | Zubat |  | Veneno/Volador | 245 |  |  | 144 |
| 42 | Golbat |  | Veneno/Volador | 455 |  |  | 145 |
| 43 | Oddish |  | Planta/Veneno | 320 | 55 |  |  |
| 44 | Gloom |  | Planta/Veneno | 395 | 56 |  |  |
| 45 | Vileplume |  | Planta/Veneno | 490 | 57 |  |  |
| 50 | Diglett |  | Tierra | 265 | 164 |  |  |
| 50 | Diglett | 1 | Tierra/Acero | 265 | 164 |  |  |
| 51 | Dugtrio |  | Tierra | 425 | 165 |  |  |
| 51 | Dugtrio | 1 | Tierra/Acero | 425 | 165 |  |  |
| 52 | Meowth |  | Normal | 290 | 182 |  |  |
| 52 | Meowth | 1 | Siniestro | 290 | 182 |  |  |
| 52 | Meowth | 2 | Acero | 290 | 182 |  |  |
| 53 | Persian |  | Normal | 440 | 184 |  |  |
| 53 | Persian | 1 | Siniestro | 440 | 184 |  |  |
| 54 | Psyduck |  | Agua | 320 |  | 146 |  |
| 55 | Golduck |  | Agua | 500 |  | 147 |  |
| 58 | Growlithe |  | Fuego | 350 | 70 |  |  |
| 59 | Arcanine |  | Fuego | 555 | 71 |  |  |
| 60 | Poliwag |  | Agua | 300 |  | 142 |  |
| 61 | Poliwhirl |  | Agua | 385 |  | 143 |  |
| 62 | Poliwrath |  | Agua/Lucha | 510 |  | 144 |  |
| 63 | Abra |  | Psíquico | 310 |  | 31 |  |
| 64 | Kadabra |  | Psíquico | 400 |  | 32 |  |
| 65 | Alakazam |  | Psíquico | 500 |  | 33 |  |
| 66 | Machop |  | Lucha | 305 | 138 |  |  |
| 67 | Machoke |  | Lucha | 405 | 139 |  |  |
| 68 | Machamp |  | Lucha | 505 | 140 |  |  |
| 72 | Tentacool |  | Agua/Veneno | 335 |  | 40 |  |
| 73 | Tentacruel |  | Agua/Veneno | 515 |  | 41 |  |
| 77 | Ponyta |  | Fuego | 410 | 333 |  | 105 |
| 77 | Ponyta | 1 | Psíquico | 410 | 333 |  | 105 |
| 78 | Rapidash |  | Fuego | 500 | 334 |  | 106 |
| 78 | Rapidash | 1 | Psíquico/Hada | 500 | 334 |  | 106 |
| 79 | Slowpoke |  | Agua/Psíquico | 315 |  | 1 |  |
| 79 | Slowpoke | 1 | Psíquico | 315 |  | 1 |  |
| 80 | Slowbro |  | Agua/Psíquico | 490 |  | 2 |  |
| 80 | Slowbro | 2 | Veneno/Psíquico | 490 |  | 2 |  |
| 81 | Magnemite |  | Eléctrico/Acero | 325 |  | 105 |  |
| 82 | Magneton |  | Eléctrico/Acero | 465 |  | 106 |  |
| 83 | Farfetch’d |  | Normal/Volador | 377 | 218 |  |  |
| 83 | Farfetch’d | 1 | Lucha | 377 | 218 |  |  |
| 90 | Shellder |  | Agua | 305 | 150 | 131 |  |
| 91 | Cloyster |  | Agua/Hielo | 525 | 151 | 132 |  |
| 92 | Gastly |  | Fantasma/Veneno | 310 | 141 |  |  |
| 93 | Haunter |  | Fantasma/Veneno | 405 | 142 |  |  |
| 94 | Gengar |  | Fantasma/Veneno | 500 | 143 |  |  |
| 95 | Onix |  | Roca/Tierra | 385 | 178 |  |  |
| 98 | Krabby |  | Agua | 325 | 98 | 38 |  |
| 99 | Kingler |  | Agua | 475 | 99 | 39 |  |
| 102 | Exeggcute |  | Planta/Psíquico | 325 |  | 205 |  |
| 103 | Exeggutor |  | Planta/Psíquico | 530 |  | 206 |  |
| 103 | Exeggutor | 1 | Planta/Dragón | 530 |  | 206 |  |
| 104 | Cubone |  | Tierra | 320 |  | 170 |  |
| 105 | Marowak |  | Tierra | 425 |  | 171 |  |
| 105 | Marowak | 1 | Fuego/Fantasma | 425 |  | 171 |  |
| 106 | Hitmonlee |  | Lucha | 455 | 108 |  |  |
| 107 | Hitmonchan |  | Lucha | 455 | 109 |  |  |
| 108 | Lickitung |  | Normal | 385 |  | 54 |  |
| 109 | Koffing |  | Veneno | 340 | 250 |  |  |
| 110 | Weezing |  | Veneno | 490 | 251 |  |  |
| 110 | Weezing | 1 | Veneno/Hada | 490 | 251 |  |  |
| 111 | Rhyhorn |  | Tierra/Roca | 345 | 264 | 183 |  |
| 112 | Rhydon |  | Tierra/Roca | 485 | 265 | 184 |  |
| 113 | Chansey |  | Normal | 450 |  | 7 |  |
| 114 | Tangela |  | Planta | 435 |  | 80 |  |
| 115 | Kangaskhan |  | Normal | 490 |  | 172 |  |
| 116 | Horsea |  | Agua | 295 |  | 198 |  |
| 117 | Seadra |  | Agua | 440 |  | 199 |  |
| 118 | Goldeen |  | Agua | 320 | 146 | 94 |  |
| 119 | Seaking |  | Agua | 450 | 147 | 95 |  |
| 120 | Staryu |  | Agua | 340 |  | 98 |  |
| 121 | Starmie |  | Agua/Psíquico | 520 |  | 99 |  |
| 122 | Mr. Mime |  | Psíquico/Hada | 460 | 365 |  | 11 |
| 122 | Mr. Mime | 1 | Hielo/Psíquico | 460 | 365 |  | 11 |
| 123 | Scyther |  | Bicho/Volador | 500 |  | 118 |  |
| 124 | Jynx |  | Hielo/Psíquico | 455 |  |  | 14 |
| 125 | Electabuzz |  | Eléctrico | 490 |  |  | 16 |
| 126 | Magmar |  | Fuego | 495 |  |  | 19 |
| 127 | Pinsir |  | Bicho | 500 |  | 120 |  |
| 128 | Tauros |  | Normal | 490 |  | 116 |  |
| 129 | Magikarp |  | Agua | 200 | 144 | 42 | 62 |
| 130 | Gyarados |  | Agua/Volador | 540 | 145 | 43 | 63 |
| 131 | Lapras |  | Agua/Hielo | 535 | 361 |  | 190 |
| 132 | Ditto |  | Normal | 288 | 373 | 207 |  |
| 133 | Eevee |  | Normal | 325 | 196 |  | 74 |
| 134 | Vaporeon |  | Agua | 525 | 197 |  | 75 |
| 135 | Jolteon |  | Eléctrico | 525 | 198 |  | 76 |
| 136 | Flareon |  | Fuego | 525 | 199 |  | 77 |
| 137 | Porygon |  | Normal | 395 |  | 208 |  |
| 138 | Omanyte |  | Roca/Agua | 355 |  |  | 123 |
| 139 | Omastar |  | Roca/Agua | 495 |  |  | 124 |
| 140 | Kabuto |  | Roca/Agua | 355 |  |  | 125 |
| 141 | Kabutops |  | Roca/Agua | 495 |  |  | 126 |
| 142 | Aerodactyl |  | Roca/Volador | 515 |  |  | 127 |
| 143 | Snorlax |  | Normal | 540 | 261 |  | 173 |
| 144 | Articuno |  | Hielo/Volador | 580 |  |  | 202 |
| 144 | Articuno | 1 | Psíquico/Volador | 580 |  |  | 202 |
| 145 | Zapdos |  | Eléctrico/Volador | 580 |  |  | 203 |
| 145 | Zapdos | 1 | Lucha/Volador | 580 |  |  | 203 |
| 146 | Moltres |  | Fuego/Volador | 580 |  |  | 204 |
| 146 | Moltres | 1 | Siniestro/Volador | 580 |  |  | 204 |
| 147 | Dratini |  | Dragón | 300 |  |  | 194 |
| 148 | Dragonair |  | Dragón | 420 |  |  | 195 |
| 149 | Dragonite |  | Dragón/Volador | 600 |  |  | 196 |
| 150 | Mewtwo |  | Psíquico | 680 |  |  |  |
| 151 | Mew |  | Psíquico | 600 |  |  |  |
| 163 | Hoothoot |  | Normal/Volador | 262 | 19 |  |  |
| 164 | Noctowl |  | Normal/Volador | 452 | 20 |  |  |
| 169 | Crobat |  | Veneno/Volador | 535 |  |  | 146 |
| 170 | Chinchou |  | Agua/Eléctrico | 330 | 220 | 188 |  |
| 171 | Lanturn |  | Agua/Eléctrico | 460 | 221 | 189 |  |
| 172 | Pichu |  | Eléctrico | 205 | 193 | 84 |  |
| 173 | Cleffa |  | Hada | 218 | 254 |  | 43 |
| 174 | Igglybuff |  | Normal/Hada | 210 |  | 11 |  |
| 175 | Togepi |  | Hada | 245 | 257 |  |  |
| 176 | Togetic |  | Hada/Volador | 405 | 258 |  |  |
| 177 | Natu |  | Psíquico/Volador | 320 | 92 |  |  |
| 178 | Xatu |  | Psíquico/Volador | 470 | 93 |  |  |
| 182 | Bellossom |  | Planta | 490 | 58 |  |  |
| 183 | Marill |  | Agua/Hada | 250 |  | 140 |  |
| 184 | Azumarill |  | Agua/Hada | 420 |  | 141 |  |
| 185 | Sudowoodo |  | Roca | 410 | 253 |  |  |
| 186 | Politoed |  | Agua | 500 |  | 145 |  |
| 194 | Wooper |  | Agua/Tierra | 210 | 100 | 58 |  |
| 195 | Quagsire |  | Agua/Tierra | 430 | 101 | 59 |  |
| 196 | Espeon |  | Psíquico | 525 | 200 |  | 79 |
| 197 | Umbreon |  | Siniestro | 525 | 201 |  | 78 |
| 199 | Slowking |  | Agua/Psíquico | 490 |  | 3 |  |
| 199 | Slowking | 1 | Veneno/Psíquico | 490 |  | 3 |  |
| 202 | Wobbuffet |  | Psíquico | 405 | 217 |  |  |
| 206 | Dunsparce |  | Normal | 415 |  | 52 |  |
| 208 | Steelix |  | Acero/Tierra | 510 | 179 |  |  |
| 211 | Qwilfish |  | Agua/Veneno | 440 | 304 |  |  |
| 212 | Scizor |  | Bicho/Acero | 500 |  | 119 |  |
| 213 | Shuckle |  | Bicho/Roca | 505 | 227 |  | 170 |
| 214 | Heracross |  | Bicho/Lucha | 500 |  | 121 |  |
| 215 | Sneasel |  | Siniestro/Hielo | 430 | 292 |  | 28 |
| 220 | Swinub |  | Hielo/Tierra | 250 | 75 |  | 7 |
| 221 | Piloswine |  | Hielo/Tierra | 450 | 76 |  | 8 |
| 222 | Corsola |  | Agua/Roca | 410 | 236 |  |  |
| 222 | Corsola | 1 | Fantasma | 410 | 236 |  |  |
| 223 | Remoraid |  | Agua | 300 | 148 | 44 |  |
| 224 | Octillery |  | Agua | 480 | 149 | 45 |  |
| 225 | Delibird |  | Hielo/Volador | 330 | 78 |  | 120 |
| 226 | Mantine |  | Agua/Volador | 485 | 355 | 47 |  |
| 227 | Skarmory |  | Acero/Volador | 465 |  | 153 |  |
| 230 | Kingdra |  | Agua/Dragón | 540 |  | 200 |  |
| 233 | Porygon2 |  | Normal | 515 |  | 209 |  |
| 236 | Tyrogue |  | Lucha | 210 | 107 |  |  |
| 237 | Hitmontop |  | Lucha | 455 | 110 |  |  |
| 238 | Smoochum |  | Hielo/Psíquico | 305 |  |  | 13 |
| 239 | Elekid |  | Eléctrico | 360 |  |  | 15 |
| 240 | Magby |  | Fuego | 365 |  |  | 18 |
| 241 | Miltank |  | Normal | 490 |  | 117 |  |
| 242 | Blissey |  | Normal | 540 |  | 8 |  |
| 243 | Raikou |  | Eléctrico | 580 |  |  |  |
| 244 | Entei |  | Fuego | 580 |  |  |  |
| 245 | Suicune |  | Agua | 580 |  |  |  |
| 246 | Larvitar |  | Roca/Tierra | 300 | 383 |  | 139 |
| 247 | Pupitar |  | Roca/Tierra | 410 | 384 |  | 140 |
| 248 | Tyranitar |  | Roca/Siniestro | 600 | 385 |  | 141 |
| 249 | Lugia |  | Psíquico/Volador | 680 |  |  |  |
| 250 | Ho-Oh |  | Fuego/Volador | 680 |  |  |  |
| 251 | Celebi |  | Psíquico/Planta | 600 |  |  |  |
| 252 | Treecko |  | Planta | 310 |  |  |  |
| 253 | Grovyle |  | Planta | 405 |  |  |  |
| 254 | Sceptile |  | Planta | 530 |  |  |  |
| 255 | Torchic |  | Fuego | 310 |  |  |  |
| 256 | Combusken |  | Fuego/Lucha | 405 |  |  |  |
| 257 | Blaziken |  | Fuego/Lucha | 530 |  |  |  |
| 258 | Mudkip |  | Agua | 310 |  |  |  |
| 259 | Marshtomp |  | Agua/Tierra | 405 |  |  |  |
| 260 | Swampert |  | Agua/Tierra | 535 |  |  |  |
| 263 | Zigzagoon |  | Normal | 240 | 31 |  | 71 |
| 263 | Zigzagoon | 1 | Siniestro/Normal | 240 | 31 |  | 71 |
| 264 | Linoone |  | Normal | 420 | 32 |  | 72 |
| 264 | Linoone | 1 | Siniestro/Normal | 420 | 32 |  | 72 |
| 270 | Lotad |  | Agua/Planta | 220 | 36 |  |  |
| 271 | Lombre |  | Agua/Planta | 340 | 37 |  |  |
| 272 | Ludicolo |  | Agua/Planta | 480 | 38 |  |  |
| 273 | Seedot |  | Planta | 220 | 39 |  |  |
| 274 | Nuzleaf |  | Planta/Siniestro | 340 | 40 |  |  |
| 275 | Shiftry |  | Planta/Siniestro | 480 | 41 |  |  |
| 278 | Wingull |  | Agua/Volador | 270 | 62 | 48 |  |
| 279 | Pelipper |  | Agua/Volador | 440 | 63 | 49 |  |
| 280 | Ralts |  | Psíquico/Hada | 198 | 120 | 34 |  |
| 281 | Kirlia |  | Psíquico/Hada | 278 | 121 | 35 |  |
| 282 | Gardevoir |  | Psíquico/Hada | 518 | 122 | 36 |  |
| 290 | Nincada |  | Bicho/Tierra | 266 | 104 |  |  |
| 291 | Ninjask |  | Bicho/Volador | 456 | 105 |  |  |
| 292 | Shedinja |  | Bicho/Fantasma | 236 | 106 |  |  |
| 293 | Whismur |  | Normal | 240 |  | 148 |  |
| 294 | Loudred |  | Normal | 360 |  | 149 |  |
| 295 | Exploud |  | Normal | 490 |  | 150 |  |
| 298 | Azurill |  | Normal/Hada | 190 |  | 139 |  |
| 302 | Sableye |  | Siniestro/Fantasma | 380 | 294 |  | 174 |
| 303 | Mawile |  | Acero/Hada | 380 | 295 |  | 175 |
| 304 | Aron |  | Acero/Roca | 330 |  |  | 191 |
| 305 | Lairon |  | Acero/Roca | 430 |  |  | 192 |
| 306 | Aggron |  | Acero/Roca | 530 |  |  | 193 |
| 309 | Electrike |  | Eléctrico | 295 | 66 |  |  |
| 310 | Manectric |  | Eléctrico | 475 | 67 |  |  |
| 315 | Roselia |  | Planta/Veneno | 400 | 60 |  |  |
| 318 | Carvanha |  | Agua/Siniestro | 305 |  | 111 |  |
| 319 | Sharpedo |  | Agua/Siniestro | 460 |  | 112 |  |
| 320 | Wailmer |  | Agua | 400 | 356 | 190 |  |
| 321 | Wailord |  | Agua | 500 | 357 | 191 |  |
| 324 | Torkoal |  | Fuego | 470 | 300 | 173 |  |
| 328 | Trapinch |  | Tierra | 290 | 321 |  |  |
| 329 | Vibrava |  | Tierra/Dragón | 340 | 322 |  |  |
| 330 | Flygon |  | Tierra/Dragón | 520 | 323 |  |  |
| 333 | Swablu |  | Normal/Volador | 310 |  |  | 35 |
| 334 | Altaria |  | Dragón/Volador | 490 |  |  | 36 |
| 337 | Lunatone |  | Roca/Psíquico | 460 | 362 |  |  |
| 338 | Solrock |  | Roca/Psíquico | 460 | 363 |  |  |
| 339 | Barboach |  | Agua/Tierra | 288 | 228 | 137 | 60 |
| 340 | Whiscash |  | Agua/Tierra | 468 | 229 | 138 | 61 |
| 341 | Corphish |  | Agua | 308 | 102 | 91 |  |
| 342 | Crawdaunt |  | Agua/Siniestro | 468 | 103 | 92 |  |
| 343 | Baltoy |  | Tierra/Psíquico | 300 | 82 |  | 151 |
| 344 | Claydol |  | Tierra/Psíquico | 500 | 83 |  | 152 |
| 345 | Lileep |  | Roca/Planta | 355 |  |  | 183 |
| 346 | Cradily |  | Roca/Planta | 495 |  |  | 184 |
| 347 | Anorith |  | Roca/Bicho | 355 |  |  | 185 |
| 348 | Armaldo |  | Roca/Bicho | 495 |  |  | 186 |
| 349 | Feebas |  | Agua | 200 | 152 |  | 188 |
| 350 | Milotic |  | Agua | 540 | 153 |  | 189 |
| 355 | Duskull |  | Fantasma | 295 | 135 |  |  |
| 356 | Dusclops |  | Fantasma | 455 | 136 |  |  |
| 359 | Absol |  | Siniestro | 465 |  |  | 107 |
| 360 | Wynaut |  | Psíquico | 260 | 216 |  |  |
| 361 | Snorunt |  | Hielo | 300 | 79 |  | 25 |
| 362 | Glalie |  | Hielo | 480 | 80 |  | 26 |
| 363 | Spheal |  | Hielo/Agua | 290 |  |  | 159 |
| 364 | Sealeo |  | Hielo/Agua | 410 |  |  | 160 |
| 365 | Walrein |  | Hielo/Agua | 530 |  |  | 161 |
| 369 | Relicanth |  | Agua/Roca | 485 |  |  | 187 |
| 371 | Bagon |  | Dragón | 300 |  |  | 113 |
| 372 | Shelgon |  | Dragón | 420 |  |  | 114 |
| 373 | Salamence |  | Dragón/Volador | 600 |  |  | 115 |
| 374 | Beldum |  | Acero/Psíquico | 300 |  |  | 129 |
| 375 | Metang |  | Acero/Psíquico | 420 |  |  | 130 |
| 376 | Metagross |  | Acero/Psíquico | 600 |  |  | 131 |
| 377 | Regirock |  | Roca | 580 |  |  | 197 |
| 378 | Regice |  | Hielo | 580 |  |  | 198 |
| 379 | Registeel |  | Acero | 580 |  |  | 199 |
| 380 | Latias |  | Dragón/Psíquico | 600 |  |  |  |
| 381 | Latios |  | Dragón/Psíquico | 600 |  |  |  |
| 382 | Kyogre |  | Agua | 670 |  |  |  |
| 383 | Groudon |  | Tierra | 670 |  |  |  |
| 384 | Rayquaza |  | Dragón/Volador | 680 |  |  |  |
| 385 | Jirachi |  | Acero/Psíquico | 600 |  |  |  |
| 403 | Shinx |  | Eléctrico | 263 |  | 25 |  |
| 404 | Luxio |  | Eléctrico | 363 |  | 26 |  |
| 405 | Luxray |  | Eléctrico | 523 |  | 27 |  |
| 406 | Budew |  | Planta/Veneno | 280 | 59 |  |  |
| 407 | Roserade |  | Planta/Veneno | 515 | 61 |  |  |
| 415 | Combee |  | Bicho/Volador | 244 | 116 | 203 |  |
| 416 | Vespiquen |  | Bicho/Volador | 474 | 117 | 204 |  |
| 420 | Cherubi |  | Planta | 275 | 128 |  |  |
| 421 | Cherrim |  | Planta | 450 | 129 |  |  |
| 421 | Cherrim | 1 | Planta | 450 | 129 |  |  |
| 422 | Shellos |  | Agua | 325 | 230 |  |  |
| 422 | Shellos | 1 | Agua | 325 | 230 |  |  |
| 423 | Gastrodon |  | Agua/Tierra | 475 | 231 |  |  |
| 423 | Gastrodon | 1 | Agua/Tierra | 475 | 231 |  |  |
| 425 | Drifloon |  | Fantasma/Volador | 348 | 124 | 135 |  |
| 426 | Drifblim |  | Fantasma/Volador | 498 | 125 | 136 |  |
| 427 | Buneary |  | Normal | 350 |  | 4 |  |
| 428 | Lopunny |  | Normal | 480 |  | 5 |  |
| 434 | Stunky |  | Veneno/Siniestro | 329 | 130 |  |  |
| 435 | Skuntank |  | Veneno/Siniestro | 479 | 131 |  |  |
| 436 | Bronzor |  | Acero/Psíquico | 300 | 118 |  | 87 |
| 437 | Bronzong |  | Acero/Psíquico | 500 | 119 |  | 88 |
| 438 | Bonsly |  | Roca | 290 | 252 |  |  |
| 439 | Mime Jr. |  | Psíquico/Hada | 310 | 364 |  | 10 |
| 440 | Happiny |  | Normal | 220 |  | 6 |  |
| 442 | Spiritomb |  | Fantasma/Siniestro | 485 |  |  | 47 |
| 443 | Gible |  | Dragón/Tierra | 300 |  |  | 116 |
| 444 | Gabite |  | Dragón/Tierra | 410 |  |  | 117 |
| 445 | Garchomp |  | Dragón/Tierra | 600 |  |  | 118 |
| 446 | Munchlax |  | Normal | 390 | 260 |  | 172 |
| 447 | Riolu |  | Lucha | 285 | 298 |  | 134 |
| 448 | Lucario |  | Lucha/Acero | 525 | 299 |  | 135 |
| 449 | Hippopotas |  | Tierra | 330 | 314 |  |  |
| 450 | Hippowdon |  | Tierra | 525 | 315 |  |  |
| 451 | Skorupi |  | Veneno/Bicho | 330 | 285 | 50 |  |
| 452 | Drapion |  | Veneno/Siniestro | 500 | 286 | 51 |  |
| 453 | Croagunk |  | Veneno/Lucha | 300 | 222 | 82 |  |
| 454 | Toxicroak |  | Veneno/Lucha | 490 | 223 | 83 |  |
| 458 | Mantyke |  | Agua/Volador | 345 | 354 | 46 |  |
| 459 | Snover |  | Planta/Hielo | 334 | 96 |  | 31 |
| 460 | Abomasnow |  | Planta/Hielo | 494 | 97 |  | 32 |
| 461 | Weavile |  | Siniestro/Hielo | 510 | 293 |  | 29 |
| 462 | Magnezone |  | Eléctrico/Acero | 535 |  | 107 |  |
| 463 | Lickilicky |  | Normal | 515 |  | 55 |  |
| 464 | Rhyperior |  | Tierra/Roca | 535 | 266 | 185 |  |
| 465 | Tangrowth |  | Planta | 535 |  | 81 |  |
| 466 | Electivire |  | Eléctrico | 540 |  |  | 17 |
| 467 | Magmortar |  | Fuego | 540 |  |  | 20 |
| 468 | Togekiss |  | Hada/Volador | 545 | 259 |  |  |
| 470 | Leafeon |  | Planta | 525 | 202 |  | 81 |
| 471 | Glaceon |  | Hielo | 525 | 203 |  | 80 |
| 473 | Mamoswine |  | Hielo/Tierra | 530 | 77 |  | 9 |
| 474 | Porygon-Z |  | Normal | 535 |  | 210 |  |
| 475 | Gallade |  | Psíquico/Lucha | 518 | 123 | 37 |  |
| 477 | Dusknoir |  | Fantasma | 525 | 137 |  |  |
| 478 | Froslass |  | Hielo/Fantasma | 480 | 81 |  | 27 |
| 479 | Rotom |  | Eléctrico/Fantasma | 440 | 372 |  |  |
| 479 | Rotom | 1 | Eléctrico/Fuego | 520 | 372 |  |  |
| 479 | Rotom | 2 | Eléctrico/Agua | 520 | 372 |  |  |
| 479 | Rotom | 3 | Eléctrico/Hielo | 520 | 372 |  |  |
| 479 | Rotom | 4 | Eléctrico/Volador | 520 | 372 |  |  |
| 479 | Rotom | 5 | Eléctrico/Planta | 520 | 372 |  |  |
| 480 | Uxie |  | Psíquico | 580 |  |  |  |
| 481 | Mesprit |  | Psíquico | 580 |  |  |  |
| 482 | Azelf |  | Psíquico | 580 |  |  |  |
| 483 | Dialga |  | Acero/Dragón | 680 |  |  |  |
| 484 | Palkia |  | Agua/Dragón | 680 |  |  |  |
| 485 | Heatran |  | Fuego/Acero | 600 |  |  |  |
| 486 | Regigigas |  | Normal | 670 |  |  |  |
| 487 | Giratina |  | Fantasma/Dragón | 680 |  |  |  |
| 487 | Giratina | 1 | Fantasma/Dragón | 680 |  |  |  |
| 488 | Cresselia |  | Psíquico | 600 |  |  |  |
| 494 | Victini |  | Psíquico/Fuego | 600 |  |  |  |
| 506 | Lillipup |  | Normal | 275 |  | 113 |  |
| 507 | Herdier |  | Normal | 370 |  | 114 |  |
| 508 | Stoutland |  | Normal | 500 |  | 115 |  |
| 509 | Purrloin |  | Siniestro | 281 | 44 |  |  |
| 510 | Liepard |  | Siniestro | 446 | 45 |  |  |
| 517 | Munna |  | Psíquico | 292 | 90 |  |  |
| 518 | Musharna |  | Psíquico | 487 | 91 |  |  |
| 519 | Pidove |  | Normal/Volador | 264 | 26 |  |  |
| 520 | Tranquill |  | Normal/Volador | 358 | 27 |  |  |
| 521 | Unfezant |  | Normal/Volador | 488 | 28 |  |  |
| 524 | Roggenrola |  | Roca | 280 | 168 | 154 |  |
| 525 | Boldore |  | Roca | 390 | 169 | 155 |  |
| 526 | Gigalith |  | Roca | 515 | 170 | 156 |  |
| 527 | Woobat |  | Psíquico/Volador | 323 | 174 | 151 |  |
| 528 | Swoobat |  | Psíquico/Volador | 425 | 175 | 152 |  |
| 529 | Drilbur |  | Tierra | 328 | 166 |  |  |
| 530 | Excadrill |  | Tierra/Acero | 508 | 167 |  |  |
| 531 | Audino |  | Normal | 445 |  |  | 21 |
| 532 | Timburr |  | Lucha | 305 | 171 |  | 57 |
| 533 | Gurdurr |  | Lucha | 405 | 172 |  | 58 |
| 534 | Conkeldurr |  | Lucha | 505 | 173 |  | 59 |
| 535 | Tympole |  | Agua | 294 | 132 |  |  |
| 536 | Palpitoad |  | Agua/Tierra | 384 | 133 |  |  |
| 537 | Seismitoad |  | Agua/Tierra | 509 | 134 |  |  |
| 538 | Throh |  | Lucha | 465 | 248 |  |  |
| 539 | Sawk |  | Lucha | 465 | 249 |  |  |
| 543 | Venipede |  | Bicho/Veneno | 260 |  | 74 |  |
| 544 | Whirlipede |  | Bicho/Veneno | 360 |  | 75 |  |
| 545 | Scolipede |  | Bicho/Veneno | 485 |  | 76 |  |
| 546 | Cottonee |  | Planta/Hada | 280 | 262 |  | 168 |
| 547 | Whimsicott |  | Planta/Hada | 480 | 263 |  | 169 |
| 548 | Petilil |  | Planta | 280 |  | 201 |  |
| 549 | Lilligant |  | Planta | 480 |  | 202 |  |
| 550 | Basculin |  | Agua | 460 | 154 |  | 64 |
| 550 | Basculin | 1 | Agua | 460 | 154 |  | 64 |
| 551 | Sandile |  | Tierra/Siniestro | 292 |  | 176 |  |
| 552 | Krokorok |  | Tierra/Siniestro | 351 |  | 177 |  |
| 553 | Krookodile |  | Tierra/Siniestro | 519 |  | 178 |  |
| 554 | Darumaka |  | Fuego | 315 | 367 |  | 103 |
| 554 | Darumaka | 1 | Hielo | 315 | 367 |  | 103 |
| 555 | Darmanitan |  | Fuego | 480 | 368 |  | 104 |
| 555 | Darmanitan | 1 | Fuego/Psíquico | 540 | 368 |  | 104 |
| 555 | Darmanitan | 2 | Hielo | 480 | 368 |  | 104 |
| 555 | Darmanitan | 3 | Hielo/Fuego | 540 | 368 |  | 104 |
| 556 | Maractus |  | Planta | 461 | 296 |  |  |
| 557 | Dwebble |  | Bicho/Roca | 325 | 86 | 122 |  |
| 558 | Crustle |  | Bicho/Roca | 485 | 87 | 123 |  |
| 559 | Scraggy |  | Siniestro/Lucha | 348 | 224 | 161 |  |
| 560 | Scrafty |  | Siniestro/Lucha | 488 | 225 | 162 |  |
| 561 | Sigilyph |  | Psíquico/Volador | 490 | 297 |  |  |
| 562 | Yamask |  | Fantasma | 303 | 327 |  |  |
| 562 | Yamask | 1 | Tierra/Fantasma | 303 | 327 |  |  |
| 563 | Cofagrigus |  | Fantasma | 483 | 329 |  |  |
| 564 | Tirtouga |  | Agua/Roca | 355 |  |  | 147 |
| 565 | Carracosta |  | Agua/Roca | 495 |  |  | 148 |
| 566 | Archen |  | Roca/Volador | 401 |  |  | 149 |
| 567 | Archeops |  | Roca/Volador | 567 |  |  | 150 |
| 568 | Trubbish |  | Veneno | 329 | 157 |  |  |
| 569 | Garbodor |  | Veneno | 474 | 158 |  |  |
| 570 | Zorua |  | Siniestro | 330 |  | 87 |  |
| 571 | Zoroark |  | Siniestro | 510 |  | 88 |  |
| 572 | Minccino |  | Normal | 300 | 50 |  |  |
| 573 | Cinccino |  | Normal | 470 | 51 |  |  |
| 574 | Gothita |  | Psíquico | 290 | 267 |  | 51 |
| 575 | Gothorita |  | Psíquico | 390 | 268 |  | 52 |
| 576 | Gothitelle |  | Psíquico | 490 | 269 |  | 53 |
| 577 | Solosis |  | Psíquico | 290 | 270 |  | 54 |
| 578 | Duosion |  | Psíquico | 370 | 271 |  | 55 |
| 579 | Reuniclus |  | Psíquico | 490 | 272 |  | 56 |
| 582 | Vanillite |  | Hielo | 305 | 72 |  | 22 |
| 583 | Vanillish |  | Hielo | 395 | 73 |  | 23 |
| 584 | Vanilluxe |  | Hielo | 535 | 74 |  | 24 |
| 587 | Emolga |  | Eléctrico/Volador | 428 |  | 102 |  |
| 588 | Karrablast |  | Bicho | 315 | 273 | 66 | 95 |
| 589 | Escavalier |  | Bicho/Acero | 495 | 274 | 67 | 96 |
| 590 | Foongus |  | Planta/Veneno | 294 |  | 77 |  |
| 591 | Amoonguss |  | Planta/Veneno | 464 |  | 78 |  |
| 592 | Frillish |  | Agua/Fantasma | 335 | 305 | 192 |  |
| 593 | Jellicent |  | Agua/Fantasma | 480 | 306 | 193 |  |
| 595 | Joltik |  | Bicho/Eléctrico | 319 | 64 |  | 93 |
| 596 | Galvantula |  | Bicho/Eléctrico | 472 | 65 |  | 94 |
| 597 | Ferroseed |  | Planta/Acero | 305 | 189 |  | 179 |
| 598 | Ferrothorn |  | Planta/Acero | 489 | 190 |  | 180 |
| 599 | Klink |  | Acero | 300 | 113 |  |  |
| 600 | Klang |  | Acero | 440 | 114 |  |  |
| 601 | Klinklang |  | Acero | 520 | 115 |  |  |
| 605 | Elgyem |  | Psíquico | 335 | 277 |  |  |
| 606 | Beheeyem |  | Psíquico | 485 | 278 |  |  |
| 607 | Litwick |  | Fantasma/Fuego | 275 | 287 |  | 48 |
| 608 | Lampent |  | Fantasma/Fuego | 370 | 288 |  | 49 |
| 609 | Chandelure |  | Fantasma/Fuego | 520 | 289 |  | 50 |
| 610 | Axew |  | Dragón | 320 | 324 |  |  |
| 611 | Fraxure |  | Dragón | 410 | 325 |  |  |
| 612 | Haxorus |  | Dragón | 540 | 326 |  |  |
| 613 | Cubchoo |  | Hielo | 305 | 279 |  | 121 |
| 614 | Beartic |  | Hielo | 505 | 280 |  | 122 |
| 615 | Cryogonal |  | Hielo | 515 |  |  | 30 |
| 616 | Shelmet |  | Bicho | 305 | 275 | 64 | 97 |
| 617 | Accelgor |  | Bicho | 495 | 276 | 65 | 98 |
| 618 | Stunfisk |  | Tierra/Eléctrico | 471 | 226 |  |  |
| 618 | Stunfisk | 1 | Tierra/Acero | 471 | 226 |  |  |
| 619 | Mienfoo |  | Lucha | 350 |  | 163 |  |
| 620 | Mienshao |  | Lucha | 510 |  | 164 |  |
| 621 | Druddigon |  | Dragón | 485 |  | 63 | 119 |
| 622 | Golett |  | Tierra/Fantasma | 303 | 88 |  | 153 |
| 623 | Golurk |  | Tierra/Fantasma | 483 | 89 |  | 154 |
| 624 | Pawniard |  | Siniestro/Acero | 340 | 246 | 29 |  |
| 625 | Bisharp |  | Siniestro/Acero | 490 | 247 | 30 |  |
| 626 | Bouffalant |  | Normal | 490 |  | 53 |  |
| 627 | Rufflet |  | Normal/Volador | 350 | 281 | 179 |  |
| 628 | Braviary |  | Normal/Volador | 510 | 282 | 180 |  |
| 629 | Vullaby |  | Siniestro/Volador | 370 | 283 | 181 |  |
| 630 | Mandibuzz |  | Siniestro/Volador | 510 | 284 | 182 |  |
| 631 | Heatmor |  | Fuego | 484 | 317 |  | 102 |
| 632 | Durant |  | Bicho/Acero | 484 | 316 |  | 101 |
| 633 | Deino |  | Siniestro/Dragón | 300 | 386 |  | 136 |
| 634 | Zweilous |  | Siniestro/Dragón | 420 | 387 |  | 137 |
| 635 | Hydreigon |  | Siniestro/Dragón | 600 | 388 |  | 138 |
| 636 | Larvesta |  | Bicho/Fuego | 360 |  | 186 |  |
| 637 | Volcarona |  | Bicho/Fuego | 550 |  | 187 |  |
| 638 | Cobalion |  | Acero/Lucha | 580 |  |  | 205 |
| 639 | Terrakion |  | Roca/Lucha | 580 |  |  | 206 |
| 640 | Virizion |  | Planta/Lucha | 580 |  |  | 207 |
| 641 | Tornadus |  | Volador | 580 |  |  |  |
| 641 | Tornadus | 1 | Volador | 580 |  |  |  |
| 642 | Thundurus |  | Eléctrico/Volador | 580 |  |  |  |
| 642 | Thundurus | 1 | Eléctrico/Volador | 580 |  |  |  |
| 643 | Reshiram |  | Dragón/Fuego | 680 |  |  |  |
| 644 | Zekrom |  | Dragón/Eléctrico | 680 |  |  |  |
| 645 | Landorus |  | Tierra/Volador | 600 |  |  |  |
| 645 | Landorus | 1 | Tierra/Volador | 600 |  |  |  |
| 646 | Kyurem |  | Dragón/Hielo | 660 |  |  |  |
| 646 | Kyurem | 1 | Dragón/Hielo | 700 |  |  |  |
| 646 | Kyurem | 2 | Dragón/Hielo | 700 |  |  |  |
| 647 | Keldeo |  | Agua/Lucha | 580 |  |  |  |
| 647 | Keldeo | 1 | Agua/Lucha | 580 |  |  |  |
| 649 | Genesect |  | Bicho/Acero | 600 |  |  |  |
| 649 | Genesect | 1 | Bicho/Acero | 600 |  |  |  |
| 649 | Genesect | 2 | Bicho/Acero | 600 |  |  |  |
| 649 | Genesect | 3 | Bicho/Acero | 600 |  |  |  |
| 649 | Genesect | 4 | Bicho/Acero | 600 |  |  |  |
| 659 | Bunnelby |  | Normal | 237 | 48 |  |  |
| 660 | Diggersby |  | Normal/Tierra | 423 | 49 |  |  |
| 661 | Fletchling |  | Normal/Volador | 278 |  | 22 |  |
| 662 | Fletchinder |  | Fuego/Volador | 382 |  | 23 |  |
| 663 | Talonflame |  | Fuego/Volador | 499 |  | 24 |  |
| 674 | Pancham |  | Lucha | 348 | 111 |  |  |
| 675 | Pangoro |  | Lucha/Siniestro | 495 | 112 |  |  |
| 677 | Espurr |  | Psíquico | 355 | 208 |  |  |
| 678 | Meowstic |  | Psíquico | 466 | 209 |  |  |
| 678 | Meowstic | 1 | Psíquico | 466 | 209 |  |  |
| 679 | Honedge |  | Acero/Fantasma | 325 | 330 |  |  |
| 680 | Doublade |  | Acero/Fantasma | 448 | 331 |  |  |
| 681 | Aegislash |  | Acero/Fantasma | 500 | 332 |  |  |
| 681 | Aegislash | 1 | Acero/Fantasma | 500 | 332 |  |  |
| 682 | Spritzee |  | Hada | 341 | 212 |  |  |
| 683 | Aromatisse |  | Hada | 462 | 213 |  |  |
| 684 | Swirlix |  | Hada | 341 | 210 |  |  |
| 685 | Slurpuff |  | Hada | 480 | 211 |  |  |
| 686 | Inkay |  | Siniestro/Psíquico | 288 | 290 | 108 |  |
| 687 | Malamar |  | Siniestro/Psíquico | 482 | 291 | 109 |  |
| 688 | Binacle |  | Roca/Agua | 306 | 234 |  |  |
| 689 | Barbaracle |  | Roca/Agua | 500 | 235 |  |  |
| 690 | Skrelp |  | Veneno/Agua | 320 |  | 194 |  |
| 691 | Dragalge |  | Veneno/Dragón | 494 |  | 195 |  |
| 692 | Clauncher |  | Agua | 330 |  | 196 |  |
| 693 | Clawitzer |  | Agua | 500 |  | 197 |  |
| 694 | Helioptile |  | Eléctrico/Normal | 289 | 318 |  |  |
| 695 | Heliolisk |  | Eléctrico/Normal | 481 | 319 |  |  |
| 696 | Tyrunt |  | Roca/Dragón | 362 |  |  | 83 |
| 697 | Tyrantrum |  | Roca/Dragón | 521 |  |  | 84 |
| 698 | Amaura |  | Roca/Hielo | 362 |  |  | 85 |
| 699 | Aurorus |  | Roca/Hielo | 521 |  |  | 86 |
| 700 | Sylveon |  | Hada | 525 | 204 |  | 82 |
| 701 | Hawlucha |  | Lucha/Volador | 500 | 320 |  |  |
| 702 | Dedenne |  | Eléctrico/Hada | 431 |  | 103 |  |
| 703 | Carbink |  | Roca/Hada | 500 |  |  | 128 |
| 704 | Goomy |  | Dragón | 300 | 389 | 60 |  |
| 705 | Sliggoo |  | Dragón | 452 | 390 | 61 |  |
| 706 | Goodra |  | Dragón | 600 | 391 | 62 |  |
| 707 | Klefki |  | Acero/Hada | 470 |  | 28 |  |
| 708 | Phantump |  | Fantasma/Planta | 309 | 338 |  | 33 |
| 709 | Trevenant |  | Fantasma/Planta | 474 | 339 |  | 34 |
| 710 | Pumpkaboo |  | Fantasma/Planta | 335 | 191 |  |  |
| 710 | Pumpkaboo | 1 | Fantasma/Planta | 335 | 191 |  |  |
| 710 | Pumpkaboo | 2 | Fantasma/Planta | 335 | 191 |  |  |
| 710 | Pumpkaboo | 3 | Fantasma/Planta | 335 | 191 |  |  |
| 711 | Gourgeist |  | Fantasma/Planta | 494 | 192 |  |  |
| 711 | Gourgeist | 1 | Fantasma/Planta | 494 | 192 |  |  |
| 711 | Gourgeist | 2 | Fantasma/Planta | 494 | 192 |  |  |
| 711 | Gourgeist | 3 | Fantasma/Planta | 494 | 192 |  |  |
| 712 | Bergmite |  | Hielo | 304 | 358 |  | 142 |
| 713 | Avalugg |  | Hielo | 514 | 359 |  | 143 |
| 714 | Noibat |  | Volador/Dragón | 245 | 176 |  | 181 |
| 715 | Noivern |  | Volador/Dragón | 535 | 177 |  | 182 |
| 716 | Xerneas |  | Hada | 680 |  |  |  |
| 716 | Xerneas | 1 | Hada | 680 |  |  |  |
| 717 | Yveltal |  | Siniestro/Volador | 680 |  |  |  |
| 718 | Zygarde |  | Dragón/Tierra | 600 |  |  |  |
| 718 | Zygarde | 1 | Dragón/Tierra | 486 |  |  |  |
| 718 | Zygarde | 2 | Dragón/Tierra | 486 |  |  |  |
| 718 | Zygarde | 3 | Dragón/Tierra | 600 |  |  |  |
| 718 | Zygarde | 4 | Dragón/Tierra | 708 |  |  |  |
| 719 | Diancie |  | Roca/Hada | 600 |  |  |  |
| 721 | Volcanion |  | Fuego/Agua | 600 |  |  |  |
| 722 | Rowlet |  | Planta/Volador | 320 |  |  |  |
| 723 | Dartrix |  | Planta/Volador | 420 |  |  |  |
| 724 | Decidueye |  | Planta/Fantasma | 530 |  |  |  |
| 725 | Litten |  | Fuego | 320 |  |  |  |
| 726 | Torracat |  | Fuego | 420 |  |  |  |
| 727 | Incineroar |  | Fuego/Siniestro | 530 |  |  |  |
| 728 | Popplio |  | Agua | 320 |  |  |  |
| 729 | Brionne |  | Agua | 420 |  |  |  |
| 730 | Primarina |  | Agua/Hada | 530 |  |  |  |
| 736 | Grubbin |  | Bicho | 300 | 16 |  |  |
| 737 | Charjabug |  | Bicho/Eléctrico | 400 | 17 |  |  |
| 738 | Vikavolt |  | Bicho/Eléctrico | 500 | 18 |  |  |
| 742 | Cutiefly |  | Bicho/Hada | 304 | 187 |  |  |
| 743 | Ribombee |  | Bicho/Hada | 464 | 188 |  |  |
| 744 | Rockruff |  | Roca | 280 |  | 157 |  |
| 744 | Rockruff | 1 | Roca | 280 |  | 157 |  |
| 745 | Lycanroc |  | Roca | 487 |  | 158 |  |
| 745 | Lycanroc | 1 | Roca | 487 |  | 158 |  |
| 745 | Lycanroc | 2 | Roca | 487 |  | 158 |  |
| 746 | Wishiwashi |  | Agua | 175 | 155 | 110 |  |
| 746 | Wishiwashi | 1 | Agua | 620 | 155 | 110 |  |
| 747 | Mareanie |  | Veneno/Agua | 305 | 307 | 127 |  |
| 748 | Toxapex |  | Veneno/Agua | 495 | 308 | 128 |  |
| 749 | Mudbray |  | Tierra | 385 | 84 |  |  |
| 750 | Mudsdale |  | Tierra | 500 | 85 |  |  |
| 751 | Dewpider |  | Agua/Bicho | 269 | 214 |  | 91 |
| 752 | Araquanid |  | Agua/Bicho | 454 | 215 |  | 92 |
| 753 | Fomantis |  | Planta | 250 |  | 17 |  |
| 754 | Lurantis |  | Planta | 480 |  | 18 |  |
| 755 | Morelull |  | Planta/Hada | 285 | 340 |  |  |
| 756 | Shiinotic |  | Planta/Hada | 405 | 341 |  |  |
| 757 | Salandit |  | Veneno/Fuego | 320 | 244 | 159 |  |
| 758 | Salazzle |  | Veneno/Fuego | 480 | 245 | 160 |  |
| 759 | Stufful |  | Normal/Lucha | 340 | 94 |  |  |
| 760 | Bewear |  | Normal/Lucha | 500 | 95 |  |  |
| 761 | Bounsweet |  | Planta | 210 | 52 |  |  |
| 762 | Steenee |  | Planta | 290 | 53 |  |  |
| 763 | Tsareena |  | Planta | 510 | 54 |  |  |
| 764 | Comfey |  | Hada | 485 |  | 79 |  |
| 765 | Oranguru |  | Normal/Psíquico | 490 | 342 | 89 |  |
| 766 | Passimian |  | Lucha | 490 | 343 | 90 |  |
| 767 | Wimpod |  | Bicho/Agua | 230 | 232 | 124 |  |
| 768 | Golisopod |  | Bicho/Agua | 530 | 233 | 125 |  |
| 769 | Sandygast |  | Fantasma/Tierra | 320 |  | 133 |  |
| 770 | Palossand |  | Fantasma/Tierra | 480 |  | 134 |  |
| 771 | Pyukumuku |  | Agua | 410 | 156 |  |  |
| 772 | Código Cero |  | Normal | 534 | 381 |  |  |
| 773 | Silvally |  | Normal | 570 | 382 |  |  |
| 773 | Silvally | 1 | Lucha | 570 | 382 |  |  |
| 773 | Silvally | 2 | Volador | 570 | 382 |  |  |
| 773 | Silvally | 3 | Veneno | 570 | 382 |  |  |
| 773 | Silvally | 4 | Tierra | 570 | 382 |  |  |
| 773 | Silvally | 5 | Roca | 570 | 382 |  |  |
| 773 | Silvally | 6 | Bicho | 570 | 382 |  |  |
| 773 | Silvally | 7 | Fantasma | 570 | 382 |  |  |
| 773 | Silvally | 8 | Acero | 570 | 382 |  |  |
| 773 | Silvally | 9 | Fuego | 570 | 382 |  |  |
| 773 | Silvally | 10 | Agua | 570 | 382 |  |  |
| 773 | Silvally | 11 | Planta | 570 | 382 |  |  |
| 773 | Silvally | 12 | Eléctrico | 570 | 382 |  |  |
| 773 | Silvally | 13 | Psíquico | 570 | 382 |  |  |
| 773 | Silvally | 14 | Hielo | 570 | 382 |  |  |
| 773 | Silvally | 15 | Dragón | 570 | 382 |  |  |
| 773 | Silvally | 16 | Siniestro | 570 | 382 |  |  |
| 773 | Silvally | 17 | Hada | 570 | 382 |  |  |
| 776 | Turtonator |  | Fuego/Dragón | 485 | 347 |  |  |
| 777 | Togedemaru |  | Eléctrico/Acero | 435 | 348 |  |  |
| 778 | Mimikyu |  | Fantasma/Hada | 476 | 301 |  | 46 |
| 778 | Mimikyu | 1 | Fantasma/Hada | 476 | 301 |  | 46 |
| 780 | Drampa |  | Normal/Dragón | 485 | 346 |  |  |
| 781 | Dhelmise |  | Fantasma/Planta | 517 | 360 |  | 162 |
| 782 | Jangmo-o |  | Dragón | 300 | 392 | 165 |  |
| 783 | Hakamo-o |  | Dragón/Lucha | 420 | 393 | 166 |  |
| 784 | Kommo-o |  | Dragón/Lucha | 600 | 394 | 167 |  |
| 785 | Tapu Koko |  | Eléctrico/Hada | 570 |  |  |  |
| 786 | Tapu Lele |  | Psíquico/Hada | 570 |  |  |  |
| 787 | Tapu Bulu |  | Planta/Hada | 570 |  |  |  |
| 788 | Tapu Fini |  | Agua/Hada | 570 |  |  |  |
| 789 | Cosmog |  | Psíquico | 200 |  |  |  |
| 790 | Cosmoem |  | Psíquico | 400 |  |  |  |
| 791 | Solgaleo |  | Psíquico/Acero | 680 |  |  |  |
| 792 | Lunala |  | Psíquico/Fantasma | 680 |  |  |  |
| 793 | Nihilego |  | Roca/Veneno | 570 |  |  |  |
| 794 | Buzzwole |  | Bicho/Lucha | 570 |  |  |  |
| 795 | Pheromosa |  | Bicho/Lucha | 570 |  |  |  |
| 796 | Xurkitree |  | Eléctrico | 570 |  |  |  |
| 797 | Celesteela |  | Acero/Volador | 570 |  |  |  |
| 798 | Kartana |  | Planta/Acero | 570 |  |  |  |
| 799 | Guzzlord |  | Siniestro/Dragón | 570 |  |  |  |
| 800 | Necrozma |  | Psíquico | 600 |  |  |  |
| 800 | Necrozma | 1 | Psíquico/Acero | 680 |  |  |  |
| 800 | Necrozma | 2 | Psíquico/Fantasma | 680 |  |  |  |
| 801 | Magearna |  | Acero/Hada | 600 |  |  |  |
| 801 | Magearna | 1 | Acero/Hada | 600 |  |  |  |
| 802 | Marshadow |  | Lucha/Fantasma | 600 |  |  |  |
| 803 | Poipole |  | Veneno | 420 |  |  |  |
| 804 | Naganadel |  | Veneno/Dragón | 540 |  |  |  |
| 805 | Stakataka |  | Roca/Acero | 570 |  |  |  |
| 806 | Blacephalon |  | Fuego/Fantasma | 570 |  |  |  |
| 807 | Zeraora |  | Eléctrico | 600 |  |  |  |
| 808 | Meltan |  | Acero | 300 |  |  |  |
| 809 | Melmetal |  | Acero | 600 |  |  |  |
| 810 | Grookey |  | Planta | 310 | 1 |  |  |
| 811 | Thwackey |  | Planta | 420 | 2 |  |  |
| 812 | Rillaboom |  | Planta | 530 | 3 |  |  |
| 813 | Scorbunny |  | Fuego | 310 | 4 |  |  |
| 814 | Raboot |  | Fuego | 420 | 5 |  |  |
| 815 | Cinderace |  | Fuego | 530 | 6 |  |  |
| 816 | Sobble |  | Agua | 310 | 7 |  |  |
| 817 | Drizzile |  | Agua | 420 | 8 |  |  |
| 818 | Inteleon |  | Agua | 530 | 9 |  |  |
| 819 | Skwovet |  | Normal | 275 | 24 | 9 | 5 |
| 820 | Greedent |  | Normal | 460 | 25 | 10 | 6 |
| 821 | Rookidee |  | Volador | 245 | 21 |  | 163 |
| 822 | Corvisquire |  | Volador | 365 | 22 |  | 164 |
| 823 | Corviknight |  | Volador/Acero | 495 | 23 |  | 165 |
| 824 | Blipbug |  | Bicho | 180 | 10 | 14 |  |
| 825 | Dottler |  | Bicho/Psíquico | 335 | 11 | 15 |  |
| 826 | Orbeetle |  | Bicho/Psíquico | 505 | 12 | 16 |  |
| 827 | Nickit |  | Siniestro | 245 | 29 |  |  |
| 828 | Thievul |  | Siniestro | 455 | 30 |  |  |
| 829 | Gossifleur |  | Planta | 250 | 126 |  | 166 |
| 830 | Eldegoss |  | Planta | 460 | 127 |  | 167 |
| 831 | Wooloo |  | Normal | 270 | 34 |  | 3 |
| 832 | Dubwool |  | Normal | 490 | 35 |  | 4 |
| 833 | Chewtle |  | Agua | 284 | 42 | 56 |  |
| 834 | Drednaw |  | Agua/Roca | 485 | 43 | 57 |  |
| 835 | Yamper |  | Eléctrico | 270 | 46 |  | 155 |
| 836 | Boltund |  | Eléctrico | 490 | 47 |  | 156 |
| 837 | Rolycoly |  | Roca | 240 | 161 |  | 176 |
| 838 | Carkol |  | Roca/Fuego | 410 | 162 |  | 177 |
| 839 | Coalossal |  | Roca/Fuego | 510 | 163 |  | 178 |
| 840 | Applin |  | Planta/Dragón | 260 | 205 | 19 |  |
| 841 | Flapple |  | Planta/Dragón | 485 | 206 | 20 |  |
| 842 | Appletun |  | Planta/Dragón | 485 | 207 | 21 |  |
| 843 | Silicobra |  | Tierra | 315 | 312 | 174 |  |
| 844 | Sandaconda |  | Tierra | 510 | 313 | 175 |  |
| 845 | Cramorant |  | Volador/Agua | 475 | 309 | 93 |  |
| 845 | Cramorant | 1 | Volador/Agua | 475 | 309 | 93 |  |
| 845 | Cramorant | 2 | Volador/Agua | 475 | 309 | 93 |  |
| 846 | Arrokuda |  | Agua | 280 | 180 | 96 |  |
| 847 | Barraskewda |  | Agua | 490 | 181 | 97 |  |
| 848 | Toxel |  | Eléctrico/Veneno | 242 | 310 |  |  |
| 849 | Toxtricity |  | Eléctrico/Veneno | 502 | 311 |  |  |
| 849 | Toxtricity | 1 | Eléctrico/Veneno | 502 | 311 |  |  |
| 850 | Sizzlipede |  | Fuego/Bicho | 305 | 159 |  | 99 |
| 851 | Centiskorch |  | Fuego/Bicho | 525 | 160 |  | 100 |
| 852 | Clobbopus |  | Lucha | 310 | 351 | 129 |  |
| 853 | Grapploct |  | Lucha | 480 | 352 | 130 |  |
| 854 | Sinistea |  | Fantasma | 308 | 335 |  | 132 |
| 854 | Sinistea | 1 | Fantasma | 308 | 335 |  | 132 |
| 855 | Polteageist |  | Fantasma | 508 | 336 |  | 133 |
| 855 | Polteageist | 1 | Fantasma | 508 | 336 |  | 133 |
| 856 | Hatenna |  | Psíquico | 265 | 241 |  | 40 |
| 857 | Hattrem |  | Psíquico | 370 | 242 |  | 41 |
| 858 | Hatterene |  | Psíquico/Hada | 510 | 243 |  | 42 |
| 859 | Impidimp |  | Siniestro/Hada | 265 | 238 |  | 37 |
| 860 | Morgrem |  | Siniestro/Hada | 370 | 239 |  | 38 |
| 861 | Grimmsnarl |  | Siniestro/Hada | 510 | 240 |  | 39 |
| 862 | Obstagoon |  | Siniestro/Normal | 520 | 33 |  | 73 |
| 863 | Perrserker |  | Acero | 440 | 183 |  |  |
| 864 | Cursola |  | Fantasma | 510 | 237 |  |  |
| 865 | Sirfetch’d |  | Lucha | 507 | 219 |  |  |
| 866 | Mr. Rime |  | Hielo/Psíquico | 520 | 366 |  | 12 |
| 867 | Runerigus |  | Tierra/Fantasma | 483 | 328 |  |  |
| 868 | Milcery |  | Hada | 270 | 185 |  |  |
| 869 | Alcremie |  | Hada | 495 | 186 |  |  |
| 869 | Alcremie | 1 | Hada | 495 | 186 |  |  |
| 869 | Alcremie | 2 | Hada | 495 | 186 |  |  |
| 869 | Alcremie | 3 | Hada | 495 | 186 |  |  |
| 869 | Alcremie | 4 | Hada | 495 | 186 |  |  |
| 869 | Alcremie | 5 | Hada | 495 | 186 |  |  |
| 869 | Alcremie | 6 | Hada | 495 | 186 |  |  |
| 869 | Alcremie | 7 | Hada | 495 | 186 |  |  |
| 869 | Alcremie | 8 | Hada | 495 | 186 |  |  |
| 870 | Falinks |  | Lucha | 470 | 345 |  |  |
| 871 | Pincurchin |  | Eléctrico | 435 | 353 | 126 | 158 |
| 872 | Snom |  | Hielo/Bicho | 185 | 349 |  | 1 |
| 873 | Frosmoth |  | Hielo/Bicho | 475 | 350 |  | 2 |
| 874 | Stonjourner |  | Roca | 470 | 369 |  | 89 |
| 875 | Eiscue |  | Hielo | 470 | 370 |  | 90 |
| 875 | Eiscue | 1 | Hielo | 470 | 370 |  | 90 |
| 876 | Indeedee |  | Psíquico/Normal | 475 | 337 |  | 171 |
| 876 | Indeedee | 1 | Psíquico/Normal | 475 | 337 |  | 171 |
| 877 | Morpeko |  | Eléctrico/Siniestro | 436 | 344 | 104 | 157 |
| 877 | Morpeko | 1 | Eléctrico/Siniestro | 436 | 344 | 104 | 157 |
| 878 | Cufant |  | Acero | 330 | 302 |  | 108 |
| 879 | Copperajah |  | Acero | 500 | 303 |  | 109 |
| 880 | Dracozolt |  | Eléctrico/Dragón | 505 | 374 |  |  |
| 881 | Arctozolt |  | Eléctrico/Hielo | 505 | 375 |  |  |
| 882 | Dracovish |  | Agua/Dragón | 505 | 376 |  |  |
| 883 | Arctovish |  | Agua/Hielo | 505 | 377 |  |  |
| 884 | Duraludon |  | Acero/Dragón | 535 | 371 |  |  |
| 885 | Dreepy |  | Dragón/Fantasma | 270 | 395 |  | 110 |
| 886 | Drakloak |  | Dragón/Fantasma | 410 | 396 |  | 111 |
| 887 | Dragapult |  | Dragón/Fantasma | 600 | 397 |  | 112 |
| 888 | Zacian |  | Hada | 670 | 398 |  |  |
| 888 | Zacian | 1 | Hada/Acero | 720 | 398 |  |  |
| 889 | Zamazenta |  | Lucha | 670 | 399 |  |  |
| 889 | Zamazenta | 1 | Lucha/Acero | 720 | 399 |  |  |
| 890 | Eternatus |  | Veneno/Dragón | 690 | 400 |  |  |
| 890 | Eternatus | 1 | Veneno/Dragón | 1125 | 400 |  |  |
| 891 | Kubfu |  | Lucha | 385 |  | 100 |  |
| 892 | Urshifu |  | Lucha/Siniestro | 550 |  | 101 |  |
| 892 | Urshifu | 1 | Lucha/Agua | 550 |  | 101 |  |
| 893 | Zarude |  | Siniestro/Planta | 600 |  | 211 |  |
| 893 | Zarude | 1 | Siniestro/Planta | 600 |  | 211 |  |
| 894 | Regieleki |  | Eléctrico | 580 |  |  | 200 |
| 895 | Regidrago |  | Dragón | 580 |  |  | 201 |
| 896 | Glastrier |  | Hielo | 580 |  |  | 208 |
| 897 | Spectrier |  | Fantasma | 580 |  |  | 209 |
| 898 | Calyrex |  | Psíquico/Planta | 500 |  |  | 210 |
| 898 | Calyrex | 1 | Psíquico/Hielo | 680 |  |  | 210 |
| 898 | Calyrex | 2 | Psíquico/Fantasma | 680 |  |  | 210 |

## 6. Encuentros salvajes de Espada

«Símbolo» = Pokémon que se ven andando por el mapa; «oculto» = los que salen de la hierba alta que se mueve, de los árboles que se mueven o pescando. El tiempo que hace (lluvia, nieve...) cambia lo que sale.

### Ruta 1 (lugar 12, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Skwovet | 3-6 | Andando (símbolo) | Normal |
| Rookidee | 3-6 | Andando (símbolo) | Normal |
| Wooloo | 3-6 | Andando (símbolo) | Normal |
| Nickit | 3-6 | Andando (símbolo) | Normal |

### Ruta 2 (lugar 18, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Skwovet | 5-7 | Andando (símbolo) | Normal |
| Rookidee | 5-7 | Andando (símbolo) | Normal |
| Nickit | 5-7 | Andando (símbolo) | Normal |
| Chewtle | 5-7 | Andando (símbolo) | Normal |
| Yamper | 5-7 | Andando (símbolo) | Normal |
| Zigzagoon (forma 1) | 5-7 | Andando (símbolo) | Normal |

### Pradera Radiante (lugar 122, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Combee | 7-10 | Andando (símbolo) | Normal |
| Bunnelby | 7-10 | Andando (símbolo) | Normal, Nublado, Lluvia, Sol abrasador, Nieve, Tormenta de arena, Niebla |
| Metapod | 7-10 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Tyrogue | 7-10 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Ralts | 7-10 | Andando (símbolo) | Nublado, Niebla |
| Wingull | 7-10 | Andando (símbolo) | Lluvia, Tormenta |
| Electrike | 7-10 | Andando (símbolo) | Tormenta |
| Vulpix | 7-10 | Andando (símbolo) | Sol abrasador |
| Vanillite | 7-10 | Andando (símbolo) | Nieve, Ventisca |
| Delibird | 7-10 | Andando (símbolo) | Ventisca |
| Baltoy | 7-10 | Andando (símbolo) | Tormenta de arena |

### Arboleda Claroscuro (lugar 124, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Oddish | 13-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta |
| Hoothoot | 13-15 | Andando (símbolo) | Normal, Nublado, Nieve, Tormenta de arena, Niebla |
| Bunnelby | 13-15 | Andando (símbolo) | Normal, Lluvia, Sol abrasador, Nieve, Ventisca, Tormenta de arena |
| Nuzleaf | 13-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Tyrogue | 13-15 | Andando (símbolo) | Nublado |
| Tympole | 13-15 | Andando (símbolo) | Lluvia, Tormenta |
| Electrike | 13-15 | Andando (símbolo) | Tormenta |
| Baltoy | 13-15 | Andando (símbolo) | Sol abrasador, Tormenta de arena |
| Vulpix | 13-15 | Andando (símbolo) | Sol abrasador |
| Delibird | 13-15 | Andando (símbolo) | Nieve, Ventisca |
| Vanillite | 13-15 | Andando (símbolo) | Ventisca |
| Purrloin | 13-15 | Andando (símbolo) | Niebla |
| Ralts | 13-15 | Andando (símbolo) | Niebla |

### Antigua Atalaya (lugar 126, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Golett | 26-29 | Andando (símbolo) | Normal |
| Duskull | 26-29 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Niebla |
| Drifloon | 26-29 | Andando (símbolo) | Normal, Nublado, Tormenta, Sol abrasador, Nieve |
| Gastly | 26-29 | Andando (símbolo) | Nublado, Lluvia, Tormenta, Ventisca, Tormenta de arena, Niebla |
| Oddish | 26-29 | Andando (símbolo) | Nublado |
| Wingull | 26-29 | Andando (símbolo) | Lluvia |
| Purrloin | 26-29 | Andando (símbolo) | Lluvia, Tormenta, Ventisca, Tormenta de arena, Niebla |
| Vulpix | 26-29 | Andando (símbolo) | Sol abrasador |
| Shuckle | 26-29 | Andando (símbolo) | Sol abrasador, Tormenta de arena |
| Delibird | 26-29 | Andando (símbolo) | Nieve, Ventisca |
| Ralts | 26-29 | Andando (símbolo) | Niebla |

### Lago Axew (este) (lugar 128, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Stufful | 10-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Oddish | 10-15 | Andando (símbolo) | Normal, Nublado, Tormenta, Niebla |
| Bounsweet | 10-15 | Andando (símbolo) | Normal |
| Pancham | 10-15 | Andando (símbolo) | Nublado, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena |
| Wingull | 10-15 | Andando (símbolo) | Lluvia |
| Grubbin | 10-15 | Andando (símbolo) | Lluvia |
| Electrike | 10-15 | Andando (símbolo) | Tormenta |
| Mudbray | 10-15 | Andando (símbolo) | Sol abrasador, Tormenta de arena |
| Vulpix | 10-15 | Andando (símbolo) | Sol abrasador |
| Snover | 10-15 | Andando (símbolo) | Nieve |
| Snorunt | 10-15 | Andando (símbolo) | Nieve, Ventisca |
| Baltoy | 10-15 | Andando (símbolo) | Tormenta de arena |
| Munna | 10-15 | Andando (símbolo) | Niebla |

### Lago Axew (oeste) (lugar 130, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Tympole | 8-14 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Nieve, Ventisca, Niebla |
| Wooper | 8-14 | Andando (símbolo) | Normal, Lluvia, Tormenta, Niebla |
| Krabby | 8-14 | Andando (símbolo) | Normal, Lluvia, Ventisca |
| Purrloin | 8-14 | Andando (símbolo) | Normal, Nublado, Sol abrasador, Nieve, Tormenta de arena, Niebla |
| Seedot | 8-14 | Andando (símbolo) | Nublado |
| Budew | 8-14 | Andando (símbolo) | Nublado |
| Wingull | 8-14 | Andando (símbolo) | Lluvia, Tormenta |
| Electrike | 8-14 | Andando (símbolo) | Tormenta |
| Dwebble | 8-14 | Andando (símbolo) | Sol abrasador, Tormenta de arena |
| Bunnelby | 8-14 | Andando (símbolo) | Sol abrasador, Tormenta de arena |
| Vulpix | 8-14 | Andando (símbolo) | Sol abrasador |
| Snorunt | 8-14 | Andando (símbolo) | Nieve |
| Vanillite | 8-14 | Andando (símbolo) | Nieve, Ventisca |
| Klink | 8-14 | Andando (símbolo) | Ventisca |
| Natu | 8-14 | Andando (símbolo) | Niebla |

### Ojo de Axew (lugar 132, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Bewear | 36-40 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Kingler | 36-40 | Andando (símbolo) | Normal, Nublado, Tormenta |
| Axew | 36-40 | Andando (símbolo) | Normal, Nublado, Lluvia, Niebla |
| Machoke | 36-40 | Andando (símbolo) | Normal, Nublado |
| Crawdaunt | 36-40 | Andando (símbolo) | Lluvia, Tormenta |
| Seismitoad | 36-40 | Andando (símbolo) | Lluvia, Tormenta |
| Crustle | 36-40 | Andando (símbolo) | Sol abrasador, Tormenta de arena |
| Mudsdale | 36-40 | Andando (símbolo) | Sol abrasador, Tormenta de arena |
| Vulpix | 36-40 | Andando (símbolo) | Sol abrasador |
| Snover | 36-40 | Andando (símbolo) | Nieve, Ventisca |
| Vanillish | 36-40 | Andando (símbolo) | Nieve, Ventisca |
| Delibird | 36-40 | Andando (símbolo) | Nieve |
| Bronzong | 36-40 | Andando (símbolo) | Ventisca |
| Claydol | 36-40 | Andando (símbolo) | Tormenta de arena, Niebla |
| Drifblim | 36-40 | Andando (símbolo) | Niebla |

### Lago Milotic (sur) (lugar 134, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Corphish | 14-16 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Nieve, Niebla |
| Stunky | 14-16 | Andando (símbolo) | Normal, Nublado, Sol abrasador, Tormenta de arena |
| Machop | 14-16 | Andando (símbolo) | Normal, Nublado, Lluvia, Sol abrasador, Nieve, Ventisca, Tormenta de arena |
| Nuzleaf | 14-16 | Andando (símbolo) | Normal, Nublado |
| Krabby | 14-16 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Nieve |
| Tympole | 14-16 | Andando (símbolo) | Lluvia, Tormenta |
| Magikarp | 14-16 | Andando (símbolo) | Lluvia |
| Joltik | 14-16 | Andando (símbolo) | Tormenta |
| Pyukumuku | 14-16 | Andando (símbolo) | Tormenta |
| Vulpix | 14-16 | Andando (símbolo) | Sol abrasador |
| Mudbray | 14-16 | Andando (símbolo) | Sol abrasador, Tormenta de arena |
| Vanillite | 14-16 | Andando (símbolo) | Nieve, Ventisca |
| Snover | 14-16 | Andando (símbolo) | Nieve |
| Klink | 14-16 | Andando (símbolo) | Ventisca |
| Delibird | 14-16 | Andando (símbolo) | Ventisca |
| Dwebble | 14-16 | Andando (símbolo) | Tormenta de arena |
| Drifloon | 14-16 | Andando (símbolo) | Niebla |
| Bronzor | 14-16 | Andando (símbolo) | Niebla |
| Ralts | 14-16 | Andando (símbolo) | Niebla |

### Silla del Gigante (lugar 136, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Bronzor | 33-38 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena |
| Nuzleaf | 33-38 | Andando (símbolo) | Normal, Lluvia |
| Machoke | 33-38 | Andando (símbolo) | Normal |
| Stufful | 33-38 | Andando (símbolo) | Normal, Tormenta de arena |
| Machop | 33-38 | Andando (símbolo) | Nublado, Nieve, Tormenta de arena |
| Gastly | 33-38 | Andando (símbolo) | Nublado, Lluvia, Sol abrasador, Niebla |
| Tyrogue | 33-38 | Andando (símbolo) | Nublado |
| Wooper | 33-38 | Andando (símbolo) | Lluvia |
| Electrike | 33-38 | Andando (símbolo) | Tormenta |
| Palpitoad | 33-38 | Andando (símbolo) | Tormenta |
| Mudbray | 33-38 | Andando (símbolo) | Sol abrasador |
| Vulpix | 33-38 | Andando (símbolo) | Sol abrasador |
| Snover | 33-38 | Andando (símbolo) | Nieve, Ventisca |
| Snorunt | 33-38 | Andando (símbolo) | Nieve, Ventisca |
| Delibird | 33-38 | Andando (símbolo) | Ventisca |
| Golett | 33-38 | Andando (símbolo) | Tormenta de arena |
| Duskull | 33-38 | Andando (símbolo) | Niebla |
| Natu | 33-38 | Andando (símbolo) | Niebla |
| Munna | 33-38 | Andando (símbolo) | Niebla |

### Lago Milotic (norte) (lugar 138, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Stunky | 26-28 | Andando (símbolo) | Normal, Nublado, Sol abrasador, Tormenta de arena, Niebla |
| Bunnelby | 26-28 | Andando (símbolo) | Normal, Sol abrasador, Tormenta de arena |
| Gloom | 26-28 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta |
| Purrloin | 26-28 | Andando (símbolo) | Nublado, Lluvia, Tormenta, Nieve, Ventisca, Niebla |
| Palpitoad | 26-28 | Andando (símbolo) | Lluvia, Tormenta |
| Dwebble | 26-28 | Andando (símbolo) | Sol abrasador, Tormenta de arena |
| Vulpix | 26-28 | Andando (símbolo) | Sol abrasador |
| Vanillite | 26-28 | Andando (símbolo) | Nieve, Ventisca |
| Snorunt | 26-28 | Andando (símbolo) | Nieve, Ventisca |
| Delibird | 26-28 | Andando (símbolo) | Nieve |
| Klink | 26-28 | Andando (símbolo) | Ventisca |
| Golett | 26-28 | Andando (símbolo) | Tormenta de arena |
| Drifloon | 26-28 | Andando (símbolo) | Niebla |
| Ralts | 26-28 | Andando (símbolo) | Niebla |

### Lago Axew (oeste) (lugar 130, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Frillish | 38-40 | Surf | Normal, Nublado, Lluvia, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Goldeen | 38-40 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Ventisca, Tormenta de arena, Niebla |
| Remoraid | 38-40 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Magikarp | 38-40 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Chinchou | 38-40 | Surf | Tormenta |
| Vanillite | 38-40 | Surf | Nieve, Ventisca |
| Shellder | 38-40 | Surf | Nieve |

### Lago Milotic (sur) (lugar 134, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Goldeen | 41-44 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Drifloon | 41-44 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Barboach | 41-44 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Wingull | 41-44 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Vanillite | 41-44 | Surf | Nieve, Ventisca |

### Lago Axew (este) (lugar 128, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Wingull | 40-43 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Shellder | 40-43 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Frillish | 40-43 | Surf | Normal, Nublado, Lluvia, Sol abrasador, Nieve, Tormenta de arena, Niebla |
| Goldeen | 40-43 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Ventisca, Tormenta de arena, Niebla |
| Chinchou | 40-43 | Surf | Tormenta |
| Vanillite | 40-43 | Surf | Nieve, Ventisca |

### Lago Milotic (norte) (lugar 138, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Frillish | 42-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Wingull | 42-45 | Surf | Normal, Nublado, Lluvia, Sol abrasador, Nieve, Niebla |
| Drifloon | 42-45 | Surf | Normal, Nublado, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Barboach | 42-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Ventisca, Tormenta de arena, Niebla |
| Goldeen | 42-45 | Surf | Lluvia, Tormenta, Tormenta de arena |
| Vanillite | 42-45 | Surf | Nieve, Ventisca |

### Ruta 3 (lugar 28, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Zigzagoon (forma 1) | 10-14 | Andando (símbolo) | Normal |
| Gossifleur | 10-14 | Andando (símbolo) | Normal |
| Vulpix | 10-14 | Andando (símbolo) | Normal |
| Stunky | 10-14 | Andando (símbolo) | Normal |
| Trubbish | 10-14 | Andando (símbolo) | Normal |
| Tyrogue | 10-14 | Andando (símbolo) | Normal |

### Mina de Galar (lugar 30, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Rolycoly | 11-14 | Andando (símbolo) | Normal |
| Timburr | 11-14 | Andando (símbolo) | Normal |
| Woobat | 11-14 | Andando (símbolo) | Normal |
| Diglett | 11-14 | Andando (símbolo) | Normal |
| Drilbur | 11-14 | Andando (símbolo) | Normal |
| Roggenrola | 11-14 | Andando (símbolo) | Normal |

### Ruta 4 (lugar 32, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Electrike | 14-16 | Andando (símbolo) | Normal |
| Meowth (forma 2) | 14-16 | Andando (símbolo) | Normal |
| Yamper | 14-16 | Andando (símbolo) | Normal |
| Pumpkaboo | 14-16 | Andando (símbolo) | Normal |
| Pumpkaboo (forma 1) | 14-16 | Andando (símbolo) | Normal |
| Pumpkaboo (forma 2) | 14-16 | Andando (símbolo) | Normal |
| Pikachu | 14-16 | Andando (símbolo) | Normal |
| Eevee | 14-16 | Andando (símbolo) | Normal |
| Pumpkaboo (forma 3) | 14-16 | Andando (símbolo) | Normal |

### Ruta 5 (lugar 40, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Stufful | 19-21 | Andando (símbolo) | Normal |
| Swirlix | 19-21 | Andando (símbolo) | Normal |
| Minccino | 19-21 | Andando (símbolo) | Normal |
| Wobbuffet | 19-21 | Andando (símbolo) | Normal |
| Farfetch’d (forma 1) | 19-21 | Andando (símbolo) | Normal |
| Drifloon | 19-21 | Andando (símbolo) | Normal |

### Mina de Galar n.º 2 (lugar 54, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Shellos (forma 1) | 20-24 | Andando (símbolo) | Normal |
| Wimpod | 20-24 | Andando (símbolo) | Normal |
| Binacle | 20-24 | Andando (símbolo) | Normal |
| Scraggy | 20-24 | Andando (símbolo) | Normal |
| Chewtle | 20-24 | Andando (símbolo) | Normal |
| Shuckle | 20-24 | Andando (símbolo) | Normal |
| Noibat | 20-24 | Andando (símbolo) | Normal |

### Afueras de Pistón (lugar 52, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Noctowl | 22-26 | Andando (símbolo) | Normal |
| Sudowoodo | 22-26 | Andando (símbolo) | Normal |
| Koffing | 22-26 | Andando (símbolo) | Normal |
| Hatenna | 22-26 | Andando (símbolo) | Normal |
| Sawk | 22-26 | Andando (símbolo) | Normal |

### Ribera de Pistón (lugar 140, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Skorupi | 26-28 | Andando (símbolo) | Normal, Lluvia, Tormenta, Sol abrasador, Tormenta de arena |
| Gossifleur | 26-28 | Andando (símbolo) | Normal |
| Munchlax | 26-28 | Andando (símbolo) | Normal |
| Wooloo | 26-28 | Andando (símbolo) | Normal, Nieve |
| Purrloin | 26-28 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Koffing | 26-28 | Andando (símbolo) | Nublado |
| Rookidee | 26-28 | Andando (símbolo) | Nublado |
| Sawk | 26-28 | Andando (símbolo) | Nublado |
| Cutiefly | 26-28 | Andando (símbolo) | Nublado, Nieve, Ventisca, Niebla |
| Wimpod | 26-28 | Andando (símbolo) | Lluvia |
| Chewtle | 26-28 | Andando (símbolo) | Lluvia |
| Dewpider | 26-28 | Andando (símbolo) | Lluvia |
| Yamper | 26-28 | Andando (símbolo) | Tormenta |
| Mareanie | 26-28 | Andando (símbolo) | Tormenta |
| Toxel | 26-28 | Andando (símbolo) | Tormenta |
| Rhyhorn | 26-28 | Andando (símbolo) | Sol abrasador, Tormenta de arena |
| Rolycoly | 26-28 | Andando (símbolo) | Sol abrasador, Tormenta de arena |
| Torkoal | 26-28 | Andando (símbolo) | Sol abrasador |
| Sneasel | 26-28 | Andando (símbolo) | Nieve, Ventisca |
| Vanillite | 26-28 | Andando (símbolo) | Nieve, Ventisca |
| Pawniard | 26-28 | Andando (símbolo) | Ventisca |
| Sudowoodo | 26-28 | Andando (símbolo) | Tormenta de arena |
| Clefairy | 26-28 | Andando (símbolo) | Niebla |
| Wobbuffet | 26-28 | Andando (símbolo) | Niebla |
| Duskull | 26-28 | Andando (símbolo) | Niebla |

### Valle Entrepuentes (lugar 142, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Cutiefly | 27-29 | Andando (símbolo) | Normal, Nublado, Sol abrasador, Niebla |
| Zigzagoon (forma 1) | 27-29 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Noibat | 27-29 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Wobbuffet | 27-29 | Andando (símbolo) | Normal, Sol abrasador |
| Toxel | 27-29 | Andando (símbolo) | Normal, Lluvia, Tormenta |
| Elgyem | 27-29 | Andando (símbolo) | Normal, Nublado, Niebla |
| Cufant | 27-29 | Andando (símbolo) | Normal, Nublado, Sol abrasador, Ventisca |
| Scraggy | 27-29 | Andando (símbolo) | Nublado, Tormenta de arena |
| Sawk | 27-29 | Andando (símbolo) | Nublado |
| Stufful | 27-29 | Andando (símbolo) | Lluvia, Tormenta, Nieve, Tormenta de arena, Niebla |
| Cramorant | 27-29 | Andando (símbolo) | Lluvia |
| Bronzor | 27-29 | Andando (símbolo) | Lluvia, Tormenta |
| Frillish | 27-29 | Andando (símbolo) | Tormenta |
| Maractus | 27-29 | Andando (símbolo) | Sol abrasador |
| Baltoy | 27-29 | Andando (símbolo) | Sol abrasador, Tormenta de arena |
| Cubchoo | 27-29 | Andando (símbolo) | Nieve, Ventisca |
| Sneasel | 27-29 | Andando (símbolo) | Nieve, Ventisca |
| Bonsly | 27-29 | Andando (símbolo) | Tormenta de arena |
| Munna | 27-29 | Andando (símbolo) | Niebla |

### Ruta 6 (lugar 68, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Yamask (forma 1) | 29-33 | Andando (símbolo) | Sol abrasador |
| Helioptile | 29-33 | Andando (símbolo) | Sol abrasador |
| Dugtrio | 29-33 | Andando (símbolo) | Sol abrasador |
| Maractus | 29-33 | Andando (símbolo) | Sol abrasador |
| Axew | 29-33 | Andando (símbolo) | Sol abrasador |
| Trapinch | 29-33 | Andando (símbolo) | Sol abrasador |

### Ruta 7 (lugar 84, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Perrserker | 37-41 | Andando (símbolo) | Normal |
| Thievul | 37-41 | Andando (símbolo) | Normal |
| Galvantula | 37-41 | Andando (símbolo) | Normal |
| Liepard | 37-41 | Andando (símbolo) | Normal |
| Inkay | 37-41 | Andando (símbolo) | Normal |
| Morpeko | 37-41 | Andando (símbolo) | Normal |

### Ruta 8 (lugar 86, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Golett | 39-41 | Andando (símbolo) | Normal |
| Gurdurr | 39-41 | Andando (símbolo) | Normal |
| Pawniard | 39-41 | Andando (símbolo) | Normal |
| Boldore | 39-41 | Andando (símbolo) | Normal |
| Togedemaru | 39-41 | Andando (símbolo) | Normal |
| Rufflet | 39-41 | Andando (símbolo) | Normal |
| Solrock | 39-41 | Andando (símbolo) | Normal |

### Ruta 8 (lugar 88, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Snom | 39-43 | Andando (símbolo) | Nieve |
| Snorunt | 39-43 | Andando (símbolo) | Nieve |
| Sneasel | 39-43 | Andando (símbolo) | Nieve |
| Vanillish | 39-43 | Andando (símbolo) | Nieve |
| Sawk | 39-43 | Andando (símbolo) | Nieve |

### Ruta 9 (lugar 90, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Pelipper | 41-44 | Andando (símbolo) | Nieve |
| Mareanie | 41-44 | Andando (símbolo) | Nieve |
| Gastrodon (forma 1) | 41-44 | Andando (símbolo) | Nieve |
| Jellicent | 41-44 | Andando (símbolo) | Nieve |
| Pyukumuku | 41-44 | Andando (símbolo) | Nieve |

### Ruta 9 (lugar 92, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Clobbopus | 39-43 | Andando (símbolo) | Nieve |
| Octillery | 39-43 | Andando (símbolo) | Nieve |
| Toxapex | 39-43 | Andando (símbolo) | Nieve |
| Barbaracle | 39-43 | Andando (símbolo) | Nieve |
| Bergmite | 39-43 | Andando (símbolo) | Nieve |
| Dhelmise | 39-43 | Andando (símbolo) | Nieve |

### Ruta 9 (lugar 94, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Bergmite | 40-44 | Andando (símbolo) | Nublado |
| Clobbopus | 40-44 | Andando (símbolo) | Nublado |
| Mareanie | 40-44 | Andando (símbolo) | Nublado |
| Jellicent | 40-44 | Andando (símbolo) | Nublado |
| Dhelmise | 40-44 | Andando (símbolo) | Nublado |

### Ruta 9 (lugar 90, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Pelipper | 39-43 | Surf | Nieve |
| Qwilfish | 39-43 | Surf | Nieve |
| Mantyke | 39-43 | Surf | Nieve |
| Jellicent | 39-43 | Surf | Nieve |

### Ruta 10 (lugar 106, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Mr. Mime (forma 1) | 45-48 | Andando (símbolo) | Ventisca |
| Cubchoo | 45-48 | Andando (símbolo) | Ventisca |
| Snover | 45-48 | Andando (símbolo) | Ventisca |
| Glalie | 45-48 | Andando (símbolo) | Ventisca |
| Vanilluxe | 45-48 | Andando (símbolo) | Ventisca |

### Llanura Pétrea (lugar 144, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Zigzagoon (forma 1) | 28-30 | Andando (símbolo) | Normal, Nublado, Lluvia, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Ninjask | 28-30 | Andando (símbolo) | Normal, Lluvia |
| Tyrogue | 28-30 | Andando (símbolo) | Normal |
| Baltoy | 28-30 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Golett | 28-30 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Machoke | 28-30 | Andando (símbolo) | Nublado |
| Scraggy | 28-30 | Andando (símbolo) | Nublado |
| Dewpider | 28-30 | Andando (símbolo) | Lluvia, Tormenta |
| Cramorant | 28-30 | Andando (símbolo) | Lluvia |
| Yamper | 28-30 | Andando (símbolo) | Tormenta |
| Toxel | 28-30 | Andando (símbolo) | Tormenta |
| Pikachu | 28-30 | Andando (símbolo) | Tormenta |
| Maractus | 28-30 | Andando (símbolo) | Sol abrasador |
| Salandit | 28-30 | Andando (símbolo) | Sol abrasador |
| Cubchoo | 28-30 | Andando (símbolo) | Nieve, Ventisca |
| Sneasel | 28-30 | Andando (símbolo) | Nieve, Ventisca |
| Ferroseed | 28-30 | Andando (símbolo) | Ventisca |
| Bonsly | 28-30 | Andando (símbolo) | Tormenta de arena |
| Dwebble | 28-30 | Andando (símbolo) | Tormenta de arena |
| Hatenna | 28-30 | Andando (símbolo) | Niebla |
| Munna | 28-30 | Andando (símbolo) | Niebla |
| Nickit | 28-30 | Andando (símbolo) | Niebla |

### Cuenca Polvorienta (lugar 146, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Nickit | 42-47 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador |
| Koffing | 42-47 | Andando (símbolo) | Normal, Lluvia |
| Scraggy | 42-47 | Andando (símbolo) | Normal, Nublado |
| Hitmonlee | 42-47 | Andando (símbolo) | Nublado |
| Electrike | 42-47 | Andando (símbolo) | Lluvia, Tormenta |
| Palpitoad | 42-47 | Andando (símbolo) | Lluvia, Tormenta |
| Hippopotas | 42-47 | Andando (símbolo) | Sol abrasador, Tormenta de arena |
| Drilbur | 42-47 | Andando (símbolo) | Sol abrasador, Tormenta de arena |
| Growlithe | 42-47 | Andando (símbolo) | Sol abrasador |
| Cubchoo | 42-47 | Andando (símbolo) | Nieve, Ventisca |
| Sneasel | 42-47 | Andando (símbolo) | Nieve |
| Vanillish | 42-47 | Andando (símbolo) | Nieve |
| Delibird | 42-47 | Andando (símbolo) | Nieve |
| Snover | 42-47 | Andando (símbolo) | Ventisca |
| Mawile | 42-47 | Andando (símbolo) | Ventisca |
| Shuckle | 42-47 | Andando (símbolo) | Tormenta de arena |
| Wobbuffet | 42-47 | Andando (símbolo) | Niebla |
| Duskull | 42-47 | Andando (símbolo) | Niebla |
| Gothorita | 42-47 | Andando (símbolo) | Niebla |

### Espejo del Gigante (lugar 148, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Woobat | 28-30 | Andando (símbolo) | Normal |
| Pumpkaboo | 28-30 | Andando (símbolo) | Normal |
| Pumpkaboo (forma 1) | 28-30 | Andando (símbolo) | Normal |
| Nickit | 28-30 | Andando (símbolo) | Normal |
| Pumpkaboo (forma 2) | 28-30 | Andando (símbolo) | Normal |
| Pumpkaboo (forma 3) | 28-30 | Andando (símbolo) | Normal |
| Tranquill | 28-30 | Andando (símbolo) | Normal, Nublado, Sol abrasador, Tormenta de arena |
| Gloom | 28-30 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Butterfree | 28-30 | Andando (símbolo) | Nublado |
| Sawk | 28-30 | Andando (símbolo) | Nublado |
| Farfetch’d (forma 1) | 28-30 | Andando (símbolo) | Nublado |
| Wimpod | 28-30 | Andando (símbolo) | Lluvia |
| Palpitoad | 28-30 | Andando (símbolo) | Lluvia |
| Chewtle | 28-30 | Andando (símbolo) | Lluvia |
| Natu | 28-30 | Andando (símbolo) | Lluvia, Tormenta, Nieve, Ventisca, Niebla |
| Helioptile | 28-30 | Andando (símbolo) | Tormenta |
| Joltik | 28-30 | Andando (símbolo) | Tormenta |
| Yamper | 28-30 | Andando (símbolo) | Tormenta |
| Durant | 28-30 | Andando (símbolo) | Sol abrasador |
| Heatmor | 28-30 | Andando (símbolo) | Sol abrasador |
| Vanillite | 28-30 | Andando (símbolo) | Nieve, Ventisca |
| Cubchoo | 28-30 | Andando (símbolo) | Nieve, Ventisca |
| Delibird | 28-30 | Andando (símbolo) | Nieve |
| Pawniard | 28-30 | Andando (símbolo) | Ventisca |
| Rhyhorn | 28-30 | Andando (símbolo) | Tormenta de arena |
| Drilbur | 28-30 | Andando (símbolo) | Tormenta de arena |
| Swirlix | 28-30 | Andando (símbolo) | Niebla |
| Morelull | 28-30 | Andando (símbolo) | Niebla |
| Cutiefly | 28-30 | Andando (símbolo) | Niebla |

### Cornisa de Artejo (lugar 150, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Wobbuffet | 29-31 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena |
| Stufful | 29-31 | Andando (símbolo) | Normal, Nublado |
| Sudowoodo | 29-31 | Andando (símbolo) | Normal, Sol abrasador, Tormenta de arena |
| Machoke | 29-31 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Ventisca, Tormenta de arena |
| Pumpkaboo | 29-31 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Pumpkaboo (forma 1) | 29-31 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Pumpkaboo (forma 2) | 29-31 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Pumpkaboo (forma 3) | 29-31 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Palpitoad | 29-31 | Andando (símbolo) | Lluvia |
| Wimpod | 29-31 | Andando (símbolo) | Tormenta |
| Maractus | 29-31 | Andando (símbolo) | Sol abrasador |
| Cubchoo | 29-31 | Andando (símbolo) | Nieve |
| Snorunt | 29-31 | Andando (símbolo) | Nieve, Ventisca |
| Sneasel | 29-31 | Andando (símbolo) | Nieve, Ventisca |
| Axew | 29-31 | Andando (símbolo) | Tormenta de arena |
| Honedge | 29-31 | Andando (símbolo) | Niebla |
| Morelull | 29-31 | Andando (símbolo) | Niebla |
| Gastly | 29-31 | Andando (símbolo) | Niebla |

### Gorro del Gigante (lugar 152, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Noctowl | 28-30 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Tormenta de arena, Niebla |
| Linoone (forma 1) | 28-30 | Andando (símbolo) | Normal, Nublado, Lluvia, Nieve, Ventisca, Niebla |
| Liepard | 28-30 | Andando (símbolo) | Normal |
| Scraggy | 28-30 | Andando (símbolo) | Normal, Nublado |
| Minccino | 28-30 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Gloom | 28-30 | Andando (símbolo) | Nublado |
| Drednaw | 28-30 | Andando (símbolo) | Lluvia, Tormenta |
| Quagsire | 28-30 | Andando (símbolo) | Lluvia, Tormenta |
| Manectric | 28-30 | Andando (símbolo) | Tormenta |
| Carkol | 28-30 | Andando (símbolo) | Sol abrasador, Tormenta de arena |
| Diggersby | 28-30 | Andando (símbolo) | Sol abrasador, Tormenta de arena |
| Torkoal | 28-30 | Andando (símbolo) | Sol abrasador |
| Vanillite | 28-30 | Andando (símbolo) | Nieve, Ventisca |
| Sneasel | 28-30 | Andando (símbolo) | Nieve, Ventisca |
| Riolu | 28-30 | Andando (símbolo) | Ventisca |
| Shuckle | 28-30 | Andando (símbolo) | Tormenta de arena |
| Gothita | 28-30 | Andando (símbolo) | Niebla |
| Clefairy | 28-30 | Andando (símbolo) | Niebla |

### Lago del Enfado (lugar 154, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Beheeyem | 55-58 | Andando (símbolo) | Normal |
| Braviary | 55-58 | Andando (símbolo) | Normal |
| Sigilyph | 55-58 | Andando (símbolo) | Normal |
| Golurk | 55-58 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Ditto | 55-58 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Garbodor | 55-58 | Andando (símbolo) | Nublado |
| Drapion | 55-58 | Andando (símbolo) | Nublado |
| Weezing (forma 1) | 55-58 | Andando (símbolo) | Nublado |
| Hitmontop | 55-58 | Andando (símbolo) | Nublado |
| Drakloak | 55-58 | Andando (símbolo) | Nublado, Lluvia, Tormenta, Niebla |
| Seismitoad | 55-58 | Andando (símbolo) | Lluvia |
| Araquanid | 55-58 | Andando (símbolo) | Lluvia |
| Golisopod | 55-58 | Andando (símbolo) | Lluvia |
| Rotom | 55-58 | Andando (símbolo) | Lluvia, Tormenta |
| Galvantula | 55-58 | Andando (símbolo) | Tormenta |
| Noivern | 55-58 | Andando (símbolo) | Tormenta |
| Haxorus | 55-58 | Andando (símbolo) | Tormenta |
| Morpeko | 55-58 | Andando (símbolo) | Tormenta |
| Ninetales | 55-58 | Andando (símbolo) | Sol abrasador |
| Durant | 55-58 | Andando (símbolo) | Sol abrasador |
| Lampent | 55-58 | Andando (símbolo) | Sol abrasador |
| Heatmor | 55-58 | Andando (símbolo) | Sol abrasador |
| Flygon | 55-58 | Andando (símbolo) | Sol abrasador |
| Glalie | 55-58 | Andando (símbolo) | Nieve |
| Abomasnow | 55-58 | Andando (símbolo) | Nieve |
| Bergmite | 55-58 | Andando (símbolo) | Nieve |
| Vanilluxe | 55-58 | Andando (símbolo) | Nieve, Ventisca |
| Klinklang | 55-58 | Andando (símbolo) | Ventisca |
| Bisharp | 55-58 | Andando (símbolo) | Ventisca |
| Copperajah | 55-58 | Andando (símbolo) | Ventisca |
| Excadrill | 55-58 | Andando (símbolo) | Tormenta de arena |
| Boldore | 55-58 | Andando (símbolo) | Tormenta de arena |
| Zweilous | 55-58 | Andando (símbolo) | Tormenta de arena |
| Wobbuffet | 55-58 | Andando (símbolo) | Niebla |
| Hatterene | 55-58 | Andando (símbolo) | Niebla |
| Gothitelle | 55-58 | Andando (símbolo) | Niebla |

### Ruta 10 (lugar 106, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Mr. Mime (forma 1) | 45-48 | Andando (símbolo) | Ventisca |
| Snover | 45-48 | Andando (símbolo) | Ventisca |
| Cubchoo | 45-48 | Andando (símbolo) | Ventisca |
| Sneasel | 45-48 | Andando (símbolo) | Ventisca |
| Duraludon | 45-48 | Andando (símbolo) | Ventisca |

### Ruta 2 (lugar 18, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Zigzagoon (forma 1) | 40-43 | Andando (símbolo 2) | Normal |
| Blipbug | 40-43 | Andando (símbolo 2) | Normal |
| Nickit | 40-43 | Andando (símbolo 2) | Normal |
| Yamper | 40-43 | Andando (símbolo 2) | Normal |

### Ruta 3 (lugar 28, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Rolycoly | 10-13 | Suelo | Normal |
| Trubbish | 10-13 | Suelo | Normal |

### Pradera Radiante (lugar 122, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Butterfree | 7-10 | Volando | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Pidove | 7-10 | Volando | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |

### Pradera Radiante (lugar 122, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Diglett | 8-10 | Suelo | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Roggenrola | 8-10 | Suelo | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |

### Pradera Radiante (lugar 122, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Pancham | 7-10 | Andando (símbolo 2) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Metapod | 7-10 | Andando (símbolo 2) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Tyrogue | 7-10 | Andando (símbolo 2) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Combee | 7-10 | Andando (símbolo 2) | Normal |
| Ralts | 7-10 | Andando (símbolo 2) | Nublado, Niebla |
| Wingull | 7-10 | Andando (símbolo 2) | Lluvia |
| Electrike | 7-10 | Andando (símbolo 2) | Tormenta |
| Vulpix | 7-10 | Andando (símbolo 2) | Sol abrasador |
| Vanillite | 7-10 | Andando (símbolo 2) | Nieve, Ventisca |
| Baltoy | 7-10 | Andando (símbolo 2) | Tormenta de arena |

### Antigua Atalaya (lugar 126, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Woobat | 26-29 | Volando | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Noibat | 26-29 | Volando | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |

### Lago Axew (este) (lugar 128, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Pidove | 12-15 | Volando | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Butterfree | 12-15 | Volando | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |

### Lago Axew (este) (lugar 128, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Butterfree | 8-11 | Volando 2 | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Pidove | 8-11 | Volando 2 | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |

### Lago Milotic (sur) (lugar 134, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Wingull | 14-16 | Volando | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Drifloon | 14-16 | Volando | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |

### Lago Milotic (sur) (lugar 134, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Machop | 14-16 | Andando (símbolo 2) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Tyrogue | 14-16 | Andando (símbolo 2) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Stunky | 14-16 | Andando (símbolo 2) | Normal, Nublado, Lluvia, Tormenta |
| Vulpix | 14-16 | Andando (símbolo 2) | Sol abrasador |
| Snover | 14-16 | Andando (símbolo 2) | Nieve, Ventisca |
| Dwebble | 14-16 | Andando (símbolo 2) | Tormenta de arena |
| Bronzor | 14-16 | Andando (símbolo 2) | Niebla |

### Ribera de Pistón (lugar 140, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Basculin | 40-43 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Arrokuda | 40-43 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Mantyke | 40-43 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Vanillite | 40-43 | Surf | Nieve, Ventisca |

### Valle Entrepuentes (lugar 142, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Goldeen | 40-43 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Qwilfish | 40-43 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Inkay | 40-43 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Vanillite | 40-43 | Surf | Nieve, Ventisca |

### Valle Entrepuentes (lugar 142, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Noibat | 27-29 | Volando | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Woobat | 27-29 | Volando | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Tranquill | 27-29 | Volando | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Vanillite | 27-29 | Volando | Nieve, Ventisca |

### Llanura Pétrea (lugar 144, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Dwebble | 28-30 | Andando (símbolo 2) | Normal, Nublado, Lluvia, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Ninjask | 28-30 | Andando (símbolo 2) | Normal, Lluvia |
| Tyrogue | 28-30 | Andando (símbolo 2) | Normal |
| Rufflet | 28-30 | Andando (símbolo 2) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Machoke | 28-30 | Andando (símbolo 2) | Nublado |
| Scraggy | 28-30 | Andando (símbolo 2) | Nublado |
| Dewpider | 28-30 | Andando (símbolo 2) | Lluvia, Tormenta |
| Yamper | 28-30 | Andando (símbolo 2) | Tormenta |
| Toxel | 28-30 | Andando (símbolo 2) | Tormenta |
| Pikachu | 28-30 | Andando (símbolo 2) | Tormenta |
| Maractus | 28-30 | Andando (símbolo 2) | Sol abrasador |
| Roggenrola | 28-30 | Andando (símbolo 2) | Sol abrasador, Tormenta de arena |
| Cubchoo | 28-30 | Andando (símbolo 2) | Nieve, Ventisca |
| Sneasel | 28-30 | Andando (símbolo 2) | Nieve, Ventisca |
| Ferroseed | 28-30 | Andando (símbolo 2) | Ventisca |
| Bonsly | 28-30 | Andando (símbolo 2) | Tormenta de arena |
| Hatenna | 28-30 | Andando (símbolo 2) | Niebla |
| Munna | 28-30 | Andando (símbolo 2) | Niebla |
| Nickit | 28-30 | Andando (símbolo 2) | Niebla |

### Llanura Pétrea (lugar 144, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Tranquill | 28-30 | Volando | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Sigilyph | 28-30 | Volando | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |

### Espejo del Gigante (lugar 148, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Tranquill | 28-30 | Volando | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Corvisquire | 28-30 | Volando | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |

### Cuenca Polvorienta (lugar 146, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Braviary | 54-54 | Volando | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Togekiss | 54-54 | Volando | Niebla |

### Espejo del Gigante (lugar 148, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Dugtrio | 31-34 | Suelo | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Excadrill | 31-34 | Suelo | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Boldore | 31-34 | Suelo | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |

### Cuenca Polvorienta (lugar 146, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Shellos (forma 1) | 41-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Tormenta de arena, Niebla |
| Frillish | 41-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Vanillite | 41-45 | Surf | Nieve |
| Inkay | 41-45 | Surf | Nieve |
| Vanillite | 41-42 | Surf | Ventisca |
| Shellos (forma 1) | 41-42 | Surf | Ventisca |
| Frillish | 41-42 | Surf | Ventisca |

### Gorro del Gigante (lugar 152, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Rolycoly | 31-34 | Suelo | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Rhyhorn | 31-34 | Suelo | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Boldore | 31-34 | Suelo | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |

### Llanura Pétrea (lugar 144, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Bounsweet | 28-30 | Andando (símbolo 3) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Machop | 28-30 | Andando (símbolo 3) | Normal, Nublado |
| Tyrogue | 28-30 | Andando (símbolo 3) | Normal |
| Scraggy | 28-30 | Andando (símbolo 3) | Nublado |
| Dewpider | 28-30 | Andando (símbolo 3) | Lluvia, Tormenta |
| Cramorant | 28-30 | Andando (símbolo 3) | Lluvia |
| Toxel | 28-30 | Andando (símbolo 3) | Tormenta |
| Pikachu | 28-30 | Andando (símbolo 3) | Tormenta |
| Maractus | 28-30 | Andando (símbolo 3) | Sol abrasador |
| Salandit | 28-30 | Andando (símbolo 3) | Sol abrasador |
| Cubchoo | 28-30 | Andando (símbolo 3) | Nieve, Ventisca |
| Sneasel | 28-30 | Andando (símbolo 3) | Nieve, Ventisca |
| Ferroseed | 28-30 | Andando (símbolo 3) | Ventisca |
| Bonsly | 28-30 | Andando (símbolo 3) | Tormenta de arena |
| Dwebble | 28-30 | Andando (símbolo 3) | Tormenta de arena |
| Hatenna | 28-30 | Andando (símbolo 3) | Niebla |
| Munna | 28-30 | Andando (símbolo 3) | Niebla |
| Nickit | 28-30 | Andando (símbolo 3) | Niebla |

### Gorro del Gigante (lugar 152, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Dottler | 28-30 | Andando (símbolo 2) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Blipbug | 28-30 | Andando (símbolo 2) | Normal |
| Hoothoot | 28-30 | Andando (símbolo 2) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Tormenta de arena, Niebla |
| Scraggy | 28-30 | Andando (símbolo 2) | Normal, Nublado |
| Gloom | 28-30 | Andando (símbolo 2) | Nublado |
| Wooper | 28-30 | Andando (símbolo 2) | Lluvia, Tormenta |
| Chewtle | 28-30 | Andando (símbolo 2) | Lluvia, Tormenta |
| Rolycoly | 28-30 | Andando (símbolo 2) | Sol abrasador |
| Torkoal | 28-30 | Andando (símbolo 2) | Sol abrasador |
| Vanillite | 28-30 | Andando (símbolo 2) | Nieve, Ventisca |
| Sneasel | 28-30 | Andando (símbolo 2) | Nieve, Ventisca |
| Riolu | 28-30 | Andando (símbolo 2) | Ventisca |
| Bunnelby | 28-30 | Andando (símbolo 2) | Tormenta de arena |
| Shuckle | 28-30 | Andando (símbolo 2) | Tormenta de arena |
| Gothita | 28-30 | Andando (símbolo 2) | Niebla |
| Clefairy | 28-30 | Andando (símbolo 2) | Niebla |

### Gorro del Gigante (lugar 152, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Chewtle | 29-32 | Andando (símbolo 3) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Blipbug | 29-32 | Andando (símbolo 3) | Normal |
| Zigzagoon (forma 1) | 29-32 | Andando (símbolo 3) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Tormenta de arena, Niebla |
| Scraggy | 29-32 | Andando (símbolo 3) | Normal, Nublado |
| Gloom | 29-32 | Andando (símbolo 3) | Nublado, Lluvia, Tormenta |
| Wooper | 29-32 | Andando (símbolo 3) | Lluvia, Tormenta |
| Rolycoly | 29-32 | Andando (símbolo 3) | Sol abrasador |
| Torkoal | 29-32 | Andando (símbolo 3) | Sol abrasador |
| Vanillite | 29-32 | Andando (símbolo 3) | Nieve, Ventisca |
| Sneasel | 29-32 | Andando (símbolo 3) | Nieve, Ventisca |
| Riolu | 29-32 | Andando (símbolo 3) | Ventisca |
| Bunnelby | 29-32 | Andando (símbolo 3) | Tormenta de arena |
| Shuckle | 29-32 | Andando (símbolo 3) | Tormenta de arena |
| Gothorita | 29-32 | Andando (símbolo 3) | Niebla |
| Clefairy | 29-32 | Andando (símbolo 3) | Niebla |

### Gorro del Gigante (lugar 152, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Solrock | 41-44 | Suelo 2 | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |

### Cornisa de Artejo (lugar 150, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Unfezant | 36-39 | Volando | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Corvisquire | 36-39 | Volando | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |

### Lago del Enfado (lugar 154, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Mantyke | 40-43 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Mantine | 40-43 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Barraskewda | 40-43 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Vanillite | 40-43 | Surf | Nieve, Ventisca |

### Bosque Oniria (lugar 8, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Skwovet | 2-3 | Andando (símbolo) | Normal |
| Rookidee | 2-3 | Andando (símbolo) | Normal |
| Blipbug | 2-3 | Andando (símbolo) | Normal |
| Grubbin | 2-3 | Andando (símbolo) | Normal |

### Bosque Oniria (lugar 8, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Weezing (forma 1) | 45-47 | Andando (símbolo 2) | Normal |
| Munna | 45-47 | Andando (símbolo 2) | Normal |
| Orbeetle | 45-47 | Andando (símbolo 2) | Normal |
| Corviknight | 45-47 | Andando (símbolo 2) | Normal |

### Ruta 2 (lugar 18, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Arrokuda | 38-40 | Surf | Normal |
| Barraskewda | 38-40 | Surf | Normal |
| Gyarados | 38-40 | Surf | Normal |

### Ruta 9 (lugar 92, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Wailmer | 39-43 | Surf | Nieve |
| Remoraid | 39-43 | Surf | Nieve |
| Mantyke | 39-43 | Surf | Nieve |
| Mantine | 39-43 | Surf | Nieve |

### Prado Reverencia (lugar 164, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Buneary | 10-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Jigglypuff | 10-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Abra | 10-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Klefki | 10-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Chansey | 10-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador |
| Inkay | 10-15 | Andando (símbolo) | Nublado |
| Krabby | 10-15 | Andando (símbolo) | Lluvia, Tormenta |
| Fomantis | 10-15 | Andando (símbolo) | Sol abrasador |
| Ralts | 10-15 | Andando (símbolo) | Niebla |
| Blissey | 10-15 | Andando (símbolo) | Niebla |

### Prado Reverencia (lugar 164, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Mantyke | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Tentacool | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Wingull | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Tentacruel | 40-45 | Surf | Nublado |
| Pelipper | 40-45 | Surf | Lluvia, Tormenta |
| Drifloon | 40-45 | Surf | Niebla |

### Prado Reverencia (lugar 164, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Slowpoke (forma 1) | 10-15 | Suelo | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |

### Bahía Circular (lugar 178, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Sandygast | 16-21 | Suelo | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |

### Llano Entrenamiento (lugar 180, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Staryu | 13-18 | Suelo | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |

### Playa Desafío (lugar 170, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Staryu | 10-15 | Suelo | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |

### Playa Desafío (lugar 170, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Corphish | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Arrokuda | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Cramorant | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |

### Humedal Frescor (lugar 166, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Skorupi | 10-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Dunsparce | 10-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Wooper | 10-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Bouffalant | 10-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Lickitung | 10-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Chansey | 10-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena |
| Pawniard | 10-15 | Andando (símbolo) | Nublado |
| Corphish | 10-15 | Andando (símbolo) | Lluvia, Tormenta |
| Fomantis | 10-15 | Andando (símbolo) | Sol abrasador |
| Blissey | 10-15 | Andando (símbolo) | Niebla |

### Humedal Frescor (lugar 166, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Wooper | 10-15 | Suelo | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Chewtle | 10-15 | Suelo | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |

### Bosque Concentración (lugar 168, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Venipede | 10-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Foongus | 10-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Tangela | 10-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Pikachu | 10-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Passimian | 10-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Chansey | 10-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena |
| Pawniard | 10-15 | Andando (símbolo) | Nublado |
| Corphish | 10-15 | Andando (símbolo) | Lluvia, Tormenta |
| Fomantis | 10-15 | Andando (símbolo) | Sol abrasador |
| Silicobra | 10-15 | Andando (símbolo) | Tormenta de arena |
| Zorua | 10-15 | Andando (símbolo) | Niebla |
| Blissey | 10-15 | Andando (símbolo) | Niebla |

### Bosque Concentración (lugar 168, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Corphish | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Arrokuda | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Cramorant | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |

### Playa Desafío (lugar 170, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Magnemite | 10-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Psyduck | 10-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Dedenne | 10-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Morpeko | 10-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Chansey | 10-15 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena |
| Inkay | 10-15 | Andando (símbolo) | Nublado |
| Shinx | 10-15 | Andando (símbolo) | Lluvia, Tormenta |
| Fomantis | 10-15 | Andando (símbolo) | Sol abrasador |
| Blissey | 10-15 | Andando (símbolo) | Niebla |

### Playa Desafío (lugar 170, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Tentacool | 40-45 | Surf 2 | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Wingull | 40-45 | Surf 2 | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Tentacruel | 40-45 | Surf 2 | Nublado |
| Pelipper | 40-45 | Surf 2 | Lluvia, Tormenta |
| Drifloon | 40-45 | Surf 2 | Niebla |

### Cueva Contienda (lugar 172, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Whismur | 13-18 | Andando (símbolo) | Normal |
| Woobat | 13-18 | Andando (símbolo) | Normal |
| Poliwag | 13-18 | Andando (símbolo) | Normal |
| Azurill | 13-18 | Andando (símbolo) | Normal |
| Lickitung | 13-18 | Andando (símbolo) | Normal |
| Chansey | 13-18 | Andando (símbolo) | Normal |

### Cueva Contienda (lugar 172, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Poliwag | 40-45 | Surf | Normal |
| Barboach | 40-45 | Surf | Normal |

### Ruta Desafío (lugar 174, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Roggenrola | 16-21 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Mienfoo | 16-21 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Salandit | 16-21 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Rockruff | 16-21 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Skarmory | 16-21 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Chansey | 16-21 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena |
| Pawniard | 16-21 | Andando (símbolo) | Nublado |
| Jangmo-o | 16-21 | Andando (símbolo) | Nublado |
| Shinx | 16-21 | Andando (símbolo) | Lluvia, Tormenta |
| Fletchling | 16-21 | Andando (símbolo) | Sol abrasador |
| Silicobra | 16-21 | Andando (símbolo) | Tormenta de arena |
| Scraggy | 16-21 | Andando (símbolo) | Tormenta de arena |
| Blissey | 16-21 | Andando (símbolo) | Niebla |

### Cueva Tenacidad (lugar 176, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Chewtle | 13-18 | Andando (símbolo) | Normal |
| Woobat | 13-18 | Andando (símbolo) | Normal |
| Wimpod | 13-18 | Andando (símbolo) | Normal |
| Pincurchin | 13-18 | Andando (símbolo) | Normal |
| Dwebble | 13-18 | Andando (símbolo) | Normal |
| Chansey | 13-18 | Andando (símbolo) | Normal |

### Cueva Tenacidad (lugar 176, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Tentacool | 40-45 | Surf | Normal |
| Clobbopus | 40-45 | Surf | Normal |

### Bahía Circular (lugar 178, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Clobbopus | 16-21 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Wingull | 16-21 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Mareanie | 16-21 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Pincurchin | 16-21 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Dwebble | 16-21 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Chansey | 16-21 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador |
| Inkay | 16-21 | Andando (símbolo) | Nublado |
| Krabby | 16-21 | Andando (símbolo) | Lluvia, Tormenta |
| Fletchling | 16-21 | Andando (símbolo) | Sol abrasador |
| Drifloon | 16-21 | Andando (símbolo) | Niebla |
| Blissey | 16-21 | Andando (símbolo) | Niebla |

### Bahía Circular (lugar 178, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Tentacool | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Wingull | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Clobbopus | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Tentacruel | 40-45 | Surf | Nublado |
| Pelipper | 40-45 | Surf | Lluvia, Tormenta |
| Fletchinder | 40-45 | Surf | Sol abrasador |
| Drifloon | 40-45 | Surf | Niebla |

### Llano Entrenamiento (lugar 180, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Lillipup | 13-18 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Tauros | 13-18 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Miltank | 13-18 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Scyther | 13-18 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Pinsir | 13-18 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Chansey | 13-18 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena |
| Inkay | 13-18 | Andando (símbolo) | Nublado |
| Shinx | 13-18 | Andando (símbolo) | Lluvia, Tormenta |
| Fomantis | 13-18 | Andando (símbolo) | Sol abrasador |
| Silicobra | 13-18 | Andando (símbolo) | Tormenta de arena |
| Blissey | 13-18 | Andando (símbolo) | Niebla |

### Gruta Calentamiento (lugar 182, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Sandshrew | 16-21 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Cubone | 16-21 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Torkoal | 16-21 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Kangaskhan | 16-21 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Chansey | 16-21 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena |
| Blissey | 16-21 | Andando (símbolo) | Niebla |

### Cuenca Arenosa (lugar 184, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Sandile | 19-24 | Andando (símbolo) | Normal, Nublado, Lluvia, Sol abrasador, Tormenta de arena, Niebla |
| Rhyhorn | 19-24 | Andando (símbolo) | Normal, Nublado, Lluvia, Sol abrasador, Tormenta de arena, Niebla |
| Torkoal | 19-24 | Andando (símbolo) | Normal, Nublado, Lluvia, Sol abrasador, Tormenta de arena, Niebla |
| Rufflet | 19-24 | Andando (símbolo) | Normal, Nublado, Lluvia, Sol abrasador, Tormenta de arena, Niebla |
| Chansey | 19-24 | Andando (símbolo) | Normal, Nublado, Lluvia, Sol abrasador, Tormenta de arena |
| Pawniard | 19-24 | Andando (símbolo) | Nublado |
| Jangmo-o | 19-24 | Andando (símbolo) | Nublado |
| Shinx | 19-24 | Andando (símbolo) | Lluvia |
| Fletchling | 19-24 | Andando (símbolo) | Sol abrasador |
| Silicobra | 19-24 | Andando (símbolo) | Tormenta de arena |
| Scraggy | 19-24 | Andando (símbolo) | Tormenta de arena |
| Blissey | 19-24 | Andando (símbolo) | Niebla |

### Mar Gimnástico (lugar 186, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Ditto | 40-45 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Exeggcute | 40-45 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Chansey | 40-45 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador |
| Blissey | 40-45 | Andando (símbolo) | Niebla |

### Mar Gimnástico (lugar 186, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Mantyke | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Tentacool | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Wingull | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Clauncher | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Gyarados | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Clawitzer | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Tentacruel | 40-45 | Surf | Nublado |
| Jellicent | 40-45 | Surf | Nublado, Niebla |
| Pelipper | 40-45 | Surf | Lluvia, Tormenta |
| Chinchou | 40-45 | Surf | Tormenta |
| Lanturn | 40-45 | Surf | Tormenta |
| Fletchinder | 40-45 | Surf | Sol abrasador |
| Drifloon | 40-45 | Surf | Niebla |

### Mar Andana (lugar 188, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Skwovet | 40-45 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Exeggcute | 40-45 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Chansey | 40-45 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador |
| Blissey | 40-45 | Andando (símbolo) | Niebla |

### Mar Andana (lugar 188, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Mantyke | 40-45 | Surf | Normal |
| Tentacool | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Wingull | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Frillish | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Clauncher | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Gyarados | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Clawitzer | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Tentacruel | 40-45 | Surf | Nublado |
| Jellicent | 40-45 | Surf | Nublado, Niebla |
| Pelipper | 40-45 | Surf | Lluvia, Tormenta |
| Chinchou | 40-45 | Surf | Tormenta |
| Lanturn | 40-45 | Surf | Tormenta |
| Fletchinder | 40-45 | Surf | Sol abrasador |
| Drifloon | 40-45 | Surf | Niebla |

### Mar Islejos (lugar 190, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Wingull | 40-45 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Exeggcute | 40-45 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Chansey | 40-45 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador |
| Blissey | 40-45 | Andando (símbolo) | Niebla |

### Mar Islejos (lugar 190, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Mantyke | 40-45 | Surf | Normal |
| Tentacool | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Wingull | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Horsea | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Clauncher | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Gyarados | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Clawitzer | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Tentacruel | 40-45 | Surf | Nublado |
| Jellicent | 40-45 | Surf | Nublado, Niebla |
| Pelipper | 40-45 | Surf | Lluvia, Tormenta |
| Chinchou | 40-45 | Surf | Tormenta |
| Lanturn | 40-45 | Surf | Tormenta |
| Fletchinder | 40-45 | Surf | Sol abrasador |
| Drifloon | 40-45 | Surf | Niebla |

### Mar Meloso (lugar 192, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Mantyke | 40-45 | Surf | Normal, Nieve, Ventisca, Tormenta de arena |
| Tentacool | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Wingull | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Wailmer | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Clauncher | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Gyarados | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Clawitzer | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Tentacruel | 40-45 | Surf | Nublado |
| Jellicent | 40-45 | Surf | Nublado, Niebla |
| Pelipper | 40-45 | Surf | Lluvia, Tormenta |
| Chinchou | 40-45 | Surf | Tormenta |
| Lanturn | 40-45 | Surf | Tormenta |
| Fletchinder | 40-45 | Surf | Sol abrasador |
| Drifloon | 40-45 | Surf | Niebla |

### Isla Melosa (lugar 194, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Combee | 40-45 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Petilil | 40-45 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Chansey | 40-45 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador |
| Blissey | 40-45 | Andando (símbolo) | Niebla |

### Isla Melosa (lugar 194, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Mantyke | 40-45 | Surf | Normal |
| Tentacool | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Wingull | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Wailmer | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Clauncher | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Gyarados | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Clawitzer | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Tentacruel | 40-45 | Surf | Nublado |
| Jellicent | 40-45 | Surf | Nublado, Niebla |
| Pelipper | 40-45 | Surf | Lluvia, Tormenta |
| Chinchou | 40-45 | Surf | Tormenta |
| Lanturn | 40-45 | Surf | Tormenta |
| Fletchinder | 40-45 | Surf | Sol abrasador |
| Drifloon | 40-45 | Surf | Niebla |

### Llano Entrenamiento (lugar 180, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Corphish | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Arrokuda | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Cramorant | 40-45 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |

### Mar Andana (lugar 188, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Sharpedo | 40-45 | Sharpedo | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |

### Mar Islejos (lugar 190, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Sharpedo | 40-45 | Sharpedo | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |

### Mar Gimnástico (lugar 186, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Sharpedo | 40-45 | Sharpedo | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |

### Mar Meloso (lugar 192, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Sharpedo | 40-45 | Sharpedo | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |

### Campo Deslizante (lugar 204, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Snom | 60-65 | Andando (símbolo) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Jynx | 60-65 | Andando (símbolo) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Piloswine | 60-65 | Andando (símbolo) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Amaura | 60-65 | Andando (símbolo) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Audino | 60-65 | Andando (símbolo) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Dubwool | 60-65 | Andando (símbolo) | Normal, Sol abrasador |
| Swablu | 60-65 | Andando (símbolo) | Nublado |
| Sneasel | 60-65 | Andando (símbolo) | Nublado |
| Phantump | 60-65 | Andando (símbolo) | Nublado |
| Magmar | 60-65 | Andando (símbolo) | Sol abrasador |
| Cryogonal | 60-65 | Andando (símbolo) | Nieve, Ventisca |
| Hatenna | 60-65 | Andando (símbolo) | Niebla |
| Impidimp | 60-65 | Andando (símbolo) | Niebla |
| Gothorita | 60-65 | Andando (símbolo) | Niebla |
| Mimikyu | 60-65 | Andando (símbolo) | Niebla |

### Campo Bajocero (lugar 208, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Jynx | 60-65 | Andando (símbolo) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Abomasnow | 60-65 | Andando (símbolo) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Amaura | 60-65 | Andando (símbolo) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Audino | 60-65 | Andando (símbolo) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Dubwool | 60-65 | Andando (símbolo) | Normal, Sol abrasador |
| Swablu | 60-65 | Andando (símbolo) | Nublado |
| Sneasel | 60-65 | Andando (símbolo) | Nublado |
| Cryogonal | 60-65 | Andando (símbolo) | Lluvia, Tormenta, Nieve, Ventisca, Tormenta de arena |
| Magmar | 60-65 | Andando (símbolo) | Sol abrasador |
| Vanillish | 60-65 | Andando (símbolo) | Nieve, Ventisca |
| Hattrem | 60-65 | Andando (símbolo) | Niebla |
| Mimikyu | 60-65 | Andando (símbolo) | Niebla |
| Gothorita | 60-65 | Andando (símbolo) | Niebla |

### Lecho del Gigante (lugar 210, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Nidoran♂ | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Nidoran♀ | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Bronzong | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Audino | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Stonjourner | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Dubwool | 60-65 | Andando (símbolo) | Normal, Sol abrasador |
| Gurdurr | 60-65 | Andando (símbolo) | Normal |
| Eevee | 60-65 | Andando (símbolo) | Normal |
| Swablu | 60-65 | Andando (símbolo) | Nublado |
| Linoone (forma 1) | 60-65 | Andando (símbolo) | Nublado |
| Lampent | 60-65 | Andando (símbolo) | Nublado, Niebla |
| Araquanid | 60-65 | Andando (símbolo) | Lluvia, Tormenta |
| Electabuzz | 60-65 | Andando (símbolo) | Tormenta |
| Galvantula | 60-65 | Andando (símbolo) | Tormenta |
| Magmar | 60-65 | Andando (símbolo) | Sol abrasador |
| Heatmor | 60-65 | Andando (símbolo) | Sol abrasador |
| Durant | 60-65 | Andando (símbolo) | Sol abrasador |
| Cryogonal | 60-65 | Andando (símbolo) | Nieve, Ventisca |
| Vanillish | 60-65 | Andando (símbolo) | Nieve, Ventisca |
| Snorunt | 60-65 | Andando (símbolo) | Nieve, Ventisca |
| Absol | 60-65 | Andando (símbolo) | Ventisca |
| Hattrem | 60-65 | Andando (símbolo) | Niebla |
| Morgrem | 60-65 | Andando (símbolo) | Niebla |
| Mimikyu | 60-65 | Andando (símbolo) | Niebla |
| Clefairy | 60-65 | Andando (símbolo) | Niebla |

### Viejo Cementerio (lugar 212, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Nidoran♂ | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Nidoran♀ | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Drakloak | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Audino | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Sinistea | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Sinistea (forma 1) | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Lampent | 60-65 | Andando (símbolo) | Nublado, Niebla |
| Phantump | 60-65 | Andando (símbolo) | Nublado |
| Araquanid | 60-65 | Andando (símbolo) | Lluvia, Tormenta |
| Galvantula | 60-65 | Andando (símbolo) | Tormenta |
| Electabuzz | 60-65 | Andando (símbolo) | Tormenta |
| Magmar | 60-65 | Andando (símbolo) | Sol abrasador |
| Heatmor | 60-65 | Andando (símbolo) | Sol abrasador |
| Durant | 60-65 | Andando (símbolo) | Sol abrasador |
| Cryogonal | 60-65 | Andando (símbolo) | Nieve, Ventisca |
| Vanillish | 60-65 | Andando (símbolo) | Nieve, Ventisca |
| Absol | 60-65 | Andando (símbolo) | Ventisca |
| Hattrem | 60-65 | Andando (símbolo) | Niebla |
| Mimikyu | 60-65 | Andando (símbolo) | Niebla |

### Desfiladero Nevado (lugar 214, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Snom | 60-65 | Andando (símbolo) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Beldum | 60-65 | Andando (símbolo) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Amaura | 60-65 | Andando (símbolo) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Audino | 60-65 | Andando (símbolo) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Dubwool | 60-65 | Andando (símbolo) | Normal, Sol abrasador |
| Druddigon | 60-65 | Andando (símbolo) | Normal, Sol abrasador |
| Phantump | 60-65 | Andando (símbolo) | Nublado |
| Sneasel | 60-65 | Andando (símbolo) | Nublado |
| Magmar | 60-65 | Andando (símbolo) | Sol abrasador |
| Cryogonal | 60-65 | Andando (símbolo) | Nieve, Ventisca |
| Snorunt | 60-65 | Andando (símbolo) | Nieve, Ventisca |
| Vanillish | 60-65 | Andando (símbolo) | Nieve, Ventisca |
| Beartic | 60-65 | Andando (símbolo) | Nieve, Ventisca |
| Delibird | 60-65 | Andando (símbolo) | Nieve |
| Absol | 60-65 | Andando (símbolo) | Ventisca |
| Darumaka (forma 1) | 60-65 | Andando (símbolo) | Ventisca |
| Morgrem | 60-65 | Andando (símbolo) | Niebla |
| Mimikyu | 60-65 | Andando (símbolo) | Niebla |
| Clefairy | 60-65 | Andando (símbolo) | Niebla |

### Túnel Ascensión (lugar 216, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Zubat | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Bagon | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Carbink | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Snorunt | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Clefairy | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Audino | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |

### Senda Blancacima (lugar 218, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Frosmoth | 60-65 | Andando (símbolo) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Snom | 60-65 | Andando (símbolo) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Audino | 60-65 | Andando (símbolo) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Druddigon | 60-65 | Andando (símbolo) | Normal, Sol abrasador |
| Swablu | 60-65 | Andando (símbolo) | Nublado |
| Absol | 60-65 | Andando (símbolo) | Ventisca |

### Suela del Gigante (lugar 222, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Copperajah | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Bronzong | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Archen | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Audino | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Claydol | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Stonjourner | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Centiskorch | 60-65 | Andando (símbolo) | Normal, Sol abrasador |
| Gurdurr | 60-65 | Andando (símbolo) | Normal |
| Swablu | 60-65 | Andando (símbolo) | Nublado |
| Phantump | 60-65 | Andando (símbolo) | Nublado |
| Araquanid | 60-65 | Andando (símbolo) | Lluvia, Tormenta |
| Galvantula | 60-65 | Andando (símbolo) | Tormenta |
| Electabuzz | 60-65 | Andando (símbolo) | Tormenta |
| Magmar | 60-65 | Andando (símbolo) | Sol abrasador |
| Cryogonal | 60-65 | Andando (símbolo) | Nieve, Ventisca |
| Vanillish | 60-65 | Andando (símbolo) | Nieve, Ventisca |
| Snorunt | 60-65 | Andando (símbolo) | Nieve, Ventisca |
| Absol | 60-65 | Andando (símbolo) | Ventisca |
| Hattrem | 60-65 | Andando (símbolo) | Niebla |
| Morgrem | 60-65 | Andando (símbolo) | Niebla |
| Mimikyu | 60-65 | Andando (símbolo) | Niebla |

### Grutas Sonamar (lugar 224, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Zubat | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Carbink | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Piloswine | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Deino | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Riolu | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Audino | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |

### Mar Gélido (lugar 226, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Spheal | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Nieve, Ventisca, Niebla |
| Avalugg | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Nieve, Ventisca, Niebla |
| Tirtouga | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Nieve, Ventisca, Niebla |
| Audino | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Nieve, Ventisca, Niebla |
| Swablu | 60-65 | Andando (símbolo) | Nublado |
| Sneasel | 60-65 | Andando (símbolo) | Nublado |
| Araquanid | 60-65 | Andando (símbolo) | Lluvia, Tormenta |
| Electabuzz | 60-65 | Andando (símbolo) | Tormenta |
| Pincurchin | 60-65 | Andando (símbolo) | Tormenta |
| Vanillish | 60-65 | Andando (símbolo) | Nieve, Ventisca |
| Beartic | 60-65 | Andando (símbolo) | Nieve, Ventisca |
| Absol | 60-65 | Andando (símbolo) | Ventisca |
| Hattrem | 60-65 | Andando (símbolo) | Niebla |
| Mimikyu | 60-65 | Andando (símbolo) | Niebla |

### Encrucijada Tresvías (lugar 228, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Bronzong | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Avalugg | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Audino | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Claydol | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Dubwool | 60-65 | Andando (símbolo) | Normal, Sol abrasador |
| Golurk | 60-65 | Andando (símbolo) | Normal, Niebla |
| Swablu | 60-65 | Andando (símbolo) | Nublado |
| Phantump | 60-65 | Andando (símbolo) | Nublado |
| Araquanid | 60-65 | Andando (símbolo) | Lluvia, Tormenta |
| Galvantula | 60-65 | Andando (símbolo) | Tormenta |
| Electabuzz | 60-65 | Andando (símbolo) | Tormenta |
| Magmar | 60-65 | Andando (símbolo) | Sol abrasador |
| Heatmor | 60-65 | Andando (símbolo) | Sol abrasador |
| Durant | 60-65 | Andando (símbolo) | Sol abrasador |
| Druddigon | 60-65 | Andando (símbolo) | Sol abrasador |
| Cryogonal | 60-65 | Andando (símbolo) | Nieve, Ventisca |
| Vanillish | 60-65 | Andando (símbolo) | Nieve, Ventisca |
| Absol | 60-65 | Andando (símbolo) | Ventisca |
| Mimikyu | 60-65 | Andando (símbolo) | Niebla |
| Hattrem | 60-65 | Andando (símbolo) | Niebla |

### Lago Bolaguna (lugar 230, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Skwovet | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Boltund | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Niebla |
| Tyrunt | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Niebla |
| Audino | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Niebla |
| Gossifleur | 60-65 | Andando (símbolo) | Normal, Sol abrasador |
| Shuckle | 60-65 | Andando (símbolo) | Normal, Sol abrasador |
| Cottonee | 60-65 | Andando (símbolo) | Normal, Lluvia |
| Corvisquire | 60-65 | Andando (símbolo) | Normal, Nieve |
| Eevee | 60-65 | Andando (símbolo) | Normal |
| Indeedee | 60-65 | Andando (símbolo) | Normal, Niebla |
| Swablu | 60-65 | Andando (símbolo) | Nublado |
| Linoone (forma 1) | 60-65 | Andando (símbolo) | Nublado |
| Morpeko | 60-65 | Andando (símbolo) | Nublado, Tormenta |
| Noivern | 60-65 | Andando (símbolo) | Nublado, Lluvia |
| Araquanid | 60-65 | Andando (símbolo) | Lluvia, Tormenta |
| Electabuzz | 60-65 | Andando (símbolo) | Tormenta |
| Galvantula | 60-65 | Andando (símbolo) | Tormenta |
| Magmar | 60-65 | Andando (símbolo) | Sol abrasador |
| Carkol | 60-65 | Andando (símbolo) | Sol abrasador |
| Cryogonal | 60-65 | Andando (símbolo) | Nieve |
| Vanillish | 60-65 | Andando (símbolo) | Nieve |
| Hattrem | 60-65 | Andando (símbolo) | Niebla |
| Mimikyu | 60-65 | Andando (símbolo) | Niebla |

### Gruta del Lago (lugar 232, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Zubat | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Aron | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Carbink | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Carkol | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Ferroseed | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Noivern | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Audino | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Mawile | 60-65 | Andando (símbolo) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |

### Lecho del Gigante (lugar 210, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Barboach | 60-65 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Basculin | 60-65 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Magikarp | 60-65 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Feebas | 60-65 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Vanillish | 60-65 | Surf | Nieve, Ventisca |

### Grutas Sonamar (lugar 224, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Barboach | 60-65 | Surf | Nublado |
| Basculin | 60-65 | Surf | Nublado |
| Magikarp | 60-65 | Surf | Nublado |
| Omanyte | 60-65 | Surf | Nublado |
| Feebas | 60-65 | Surf | Nublado |

### Mar Gélido (lugar 226, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Avalugg | 60-65 | Surf | Normal, Nublado, Lluvia, Tormenta, Nieve, Ventisca, Niebla |
| Wailmer | 60-65 | Surf | Normal, Nublado, Lluvia, Tormenta, Nieve, Ventisca, Niebla |
| Tirtouga | 60-65 | Surf | Normal, Nublado, Lluvia, Tormenta, Nieve, Ventisca, Niebla |
| Pincurchin | 60-65 | Surf | Tormenta |
| Cryogonal | 60-65 | Surf | Nieve, Ventisca |
| Vanillish | 60-65 | Surf | Nieve, Ventisca |
| Lapras | 60-65 | Surf | Nieve, Ventisca |

### Lago Bolaguna (lugar 230, símbolo)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Basculin | 60-65 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Niebla |
| Barboach | 60-65 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Niebla |
| Magikarp | 60-65 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Niebla |
| Anorith | 60-65 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Niebla |
| Dratini | 60-65 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Niebla |
| Relicanth | 60-65 | Surf | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Niebla |
| Vanillish | 60-65 | Surf | Nieve |

### Ruta 1 (lugar 12, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Skwovet | 2-5 | Hierba alta (oculto) | Normal |
| Blipbug | 2-5 | Hierba alta (oculto) | Normal |
| Caterpie | 2-5 | Hierba alta (oculto) | Normal |
| Grubbin | 2-5 | Hierba alta (oculto) | Normal |
| Hoothoot | 2-5 | Hierba alta (oculto) | Normal |

### Ruta 2 (lugar 18, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Blipbug | 4-6 | Hierba alta (oculto) | Normal |
| Rookidee | 4-6 | Hierba alta (oculto) | Normal |
| Seedot | 4-6 | Hierba alta (oculto) | Normal |
| Purrloin | 4-6 | Hierba alta (oculto) | Normal |
| Hoothoot | 4-6 | Hierba alta (oculto) | Normal |
| Magikarp | 4-6 | Hierba alta (oculto) | Pesca |
| Chewtle | 4-6 | Hierba alta (oculto) | Pesca |
| Arrokuda | 4-6 | Hierba alta (oculto) | Pesca |

### Pradera Radiante (lugar 122, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Bunnelby | 7-9 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Minccino | 7-9 | Hierba alta (oculto) | Normal, Nieve |
| Bounsweet | 7-9 | Hierba alta (oculto) | Normal |
| Metapod | 7-9 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Niebla |
| Oddish | 7-9 | Hierba alta (oculto) | Nublado |
| Budew | 7-9 | Hierba alta (oculto) | Nublado |
| Nuzleaf | 7-9 | Hierba alta (oculto) | Lluvia |
| Wingull | 7-9 | Hierba alta (oculto) | Lluvia |
| Joltik | 7-9 | Hierba alta (oculto) | Tormenta |
| Electrike | 7-9 | Hierba alta (oculto) | Tormenta |
| Baltoy | 7-9 | Hierba alta (oculto) | Sol abrasador, Tormenta de arena |
| Mudbray | 7-9 | Hierba alta (oculto) | Sol abrasador |
| Vulpix | 7-9 | Hierba alta (oculto) | Sol abrasador |
| Vanillite | 7-9 | Hierba alta (oculto) | Nieve |
| Swinub | 7-9 | Hierba alta (oculto) | Nieve, Ventisca |
| Delibird | 7-9 | Hierba alta (oculto) | Ventisca |
| Snorunt | 7-9 | Hierba alta (oculto) | Ventisca |
| Dwebble | 7-9 | Hierba alta (oculto) | Tormenta de arena |
| Golett | 7-9 | Hierba alta (oculto) | Tormenta de arena |
| Munna | 7-9 | Hierba alta (oculto) | Niebla |
| Natu | 7-9 | Hierba alta (oculto) | Niebla |
| Skwovet | 7-10 | Hierba alta (oculto) | Árboles que se mueven |
| Cherubi | 7-10 | Hierba alta (oculto) | Árboles que se mueven |

### Arboleda Claroscuro (lugar 124, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Seedot | 11-15 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Niebla |
| Budew | 11-15 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Bunnelby | 11-15 | Hierba alta (oculto) | Normal, Sol abrasador, Nieve, Ventisca, Tormenta de arena |
| Bounsweet | 11-15 | Hierba alta (oculto) | Normal, Tormenta de arena |
| Stufful | 11-15 | Hierba alta (oculto) | Nublado |
| Stunky | 11-15 | Hierba alta (oculto) | Nublado |
| Tympole | 11-15 | Hierba alta (oculto) | Lluvia |
| Grubbin | 11-15 | Hierba alta (oculto) | Lluvia, Tormenta |
| Joltik | 11-15 | Hierba alta (oculto) | Tormenta |
| Vulpix | 11-15 | Hierba alta (oculto) | Sol abrasador |
| Mudbray | 11-15 | Hierba alta (oculto) | Sol abrasador |
| Snover | 11-15 | Hierba alta (oculto) | Nieve |
| Vanillite | 11-15 | Hierba alta (oculto) | Nieve, Ventisca |
| Snorunt | 11-15 | Hierba alta (oculto) | Nieve, Ventisca |
| Klink | 11-15 | Hierba alta (oculto) | Ventisca |
| Baltoy | 11-15 | Hierba alta (oculto) | Tormenta de arena |
| Golett | 11-15 | Hierba alta (oculto) | Tormenta de arena |
| Ralts | 11-15 | Hierba alta (oculto) | Niebla |
| Purrloin | 11-15 | Hierba alta (oculto) | Niebla |
| Skwovet | 11-15 | Hierba alta (oculto) | Árboles que se mueven |
| Cherubi | 11-15 | Hierba alta (oculto) | Árboles que se mueven |

### Antigua Atalaya (lugar 126, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Golett | 11-14 | Hierba alta (oculto) | Normal, Sol abrasador, Tormenta de arena |
| Drifloon | 11-14 | Hierba alta (oculto) | Normal, Sol abrasador, Nieve, Ventisca |
| Bounsweet | 11-14 | Hierba alta (oculto) | Normal, Nublado |
| Pidove | 11-14 | Hierba alta (oculto) | Normal, Lluvia, Tormenta, Tormenta de arena, Niebla |
| Duskull | 11-14 | Hierba alta (oculto) | Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Machop | 11-14 | Hierba alta (oculto) | Nublado |
| Gastly | 11-14 | Hierba alta (oculto) | Nublado |
| Tympole | 11-14 | Hierba alta (oculto) | Lluvia |
| Wingull | 11-14 | Hierba alta (oculto) | Lluvia |
| Electrike | 11-14 | Hierba alta (oculto) | Tormenta |
| Grubbin | 11-14 | Hierba alta (oculto) | Tormenta |
| Vulpix | 11-14 | Hierba alta (oculto) | Sol abrasador |
| Snorunt | 11-14 | Hierba alta (oculto) | Nieve, Ventisca |
| Snover | 11-14 | Hierba alta (oculto) | Nieve, Ventisca |
| Dwebble | 11-14 | Hierba alta (oculto) | Tormenta de arena |
| Purrloin | 11-14 | Hierba alta (oculto) | Niebla |
| Skwovet | 11-14 | Hierba alta (oculto) | Árboles que se mueven |
| Cherubi | 11-14 | Hierba alta (oculto) | Árboles que se mueven |

### Lago Axew (este) (lugar 128, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Oddish | 8-12 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta |
| Bunnelby | 8-12 | Hierba alta (oculto) | Normal |
| Pidove | 8-12 | Hierba alta (oculto) | Normal |
| Stufful | 8-12 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Budew | 8-12 | Hierba alta (oculto) | Nublado |
| Minccino | 8-12 | Hierba alta (oculto) | Nublado, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Wingull | 8-12 | Hierba alta (oculto) | Lluvia |
| Grubbin | 8-12 | Hierba alta (oculto) | Lluvia |
| Joltik | 8-12 | Hierba alta (oculto) | Tormenta |
| Electrike | 8-12 | Hierba alta (oculto) | Tormenta |
| Mudbray | 8-12 | Hierba alta (oculto) | Sol abrasador |
| Vulpix | 8-12 | Hierba alta (oculto) | Sol abrasador |
| Onix | 8-12 | Hierba alta (oculto) | Sol abrasador, Tormenta de arena |
| Snorunt | 8-12 | Hierba alta (oculto) | Nieve |
| Snover | 8-12 | Hierba alta (oculto) | Nieve, Ventisca |
| Vanillite | 8-12 | Hierba alta (oculto) | Ventisca |
| Dwebble | 8-12 | Hierba alta (oculto) | Tormenta de arena |
| Baltoy | 8-12 | Hierba alta (oculto) | Tormenta de arena |
| Purrloin | 8-12 | Hierba alta (oculto) | Niebla |
| Munna | 8-12 | Hierba alta (oculto) | Niebla |
| Magikarp | 8-12 | Hierba alta (oculto) | Pesca |
| Goldeen | 8-12 | Hierba alta (oculto) | Pesca |
| Shellder | 8-12 | Hierba alta (oculto) | Pesca |
| Wishiwashi | 8-12 | Hierba alta (oculto) | Pesca |

### Lago Axew (oeste) (lugar 130, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Wooper | 7-11 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta de arena |
| Krabby | 7-11 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Niebla |
| Wingull | 7-11 | Hierba alta (oculto) | Normal, Lluvia, Nieve, Niebla |
| Bounsweet | 7-11 | Hierba alta (oculto) | Normal |
| Pancham | 7-11 | Hierba alta (oculto) | Nublado, Sol abrasador |
| Tyrogue | 7-11 | Hierba alta (oculto) | Nublado |
| Tympole | 7-11 | Hierba alta (oculto) | Lluvia, Tormenta |
| Electrike | 7-11 | Hierba alta (oculto) | Tormenta |
| Joltik | 7-11 | Hierba alta (oculto) | Tormenta |
| Vulpix | 7-11 | Hierba alta (oculto) | Sol abrasador |
| Baltoy | 7-11 | Hierba alta (oculto) | Sol abrasador, Tormenta de arena |
| Bunnelby | 7-11 | Hierba alta (oculto) | Sol abrasador, Ventisca |
| Vanillite | 7-11 | Hierba alta (oculto) | Nieve, Ventisca |
| Delibird | 7-11 | Hierba alta (oculto) | Nieve, Ventisca |
| Snorunt | 7-11 | Hierba alta (oculto) | Nieve |
| Klink | 7-11 | Hierba alta (oculto) | Ventisca |
| Nincada | 7-11 | Hierba alta (oculto) | Tormenta de arena |
| Mudbray | 7-11 | Hierba alta (oculto) | Tormenta de arena |
| Natu | 7-11 | Hierba alta (oculto) | Niebla |
| Ralts | 7-11 | Hierba alta (oculto) | Niebla |
| Magikarp | 7-11 | Hierba alta (oculto) | Pesca |
| Goldeen | 7-11 | Hierba alta (oculto) | Pesca |
| Remoraid | 7-11 | Hierba alta (oculto) | Pesca |
| Wishiwashi | 7-11 | Hierba alta (oculto) | Pesca |

### Ojo de Axew (lugar 132, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Unfezant | 35-40 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Niebla |
| Diggersby | 35-40 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Bewear | 35-40 | Hierba alta (oculto) | Normal |
| Steenee | 35-40 | Hierba alta (oculto) | Normal |
| Roselia | 35-40 | Hierba alta (oculto) | Nublado |
| Gloom | 35-40 | Hierba alta (oculto) | Nublado |
| Pelipper | 35-40 | Hierba alta (oculto) | Lluvia |
| Charjabug | 35-40 | Hierba alta (oculto) | Lluvia |
| Crawdaunt | 35-40 | Hierba alta (oculto) | Tormenta |
| Manectric | 35-40 | Hierba alta (oculto) | Tormenta |
| Vulpix | 35-40 | Hierba alta (oculto) | Sol abrasador |
| Mudsdale | 35-40 | Hierba alta (oculto) | Sol abrasador, Tormenta de arena |
| Snover | 35-40 | Hierba alta (oculto) | Nieve, Ventisca |
| Vanillish | 35-40 | Hierba alta (oculto) | Nieve |
| Klink | 35-40 | Hierba alta (oculto) | Ventisca |
| Delibird | 35-40 | Hierba alta (oculto) | Ventisca |
| Baltoy | 35-40 | Hierba alta (oculto) | Tormenta de arena |
| Crustle | 35-40 | Hierba alta (oculto) | Tormenta de arena |
| Munna | 35-40 | Hierba alta (oculto) | Niebla |
| Liepard | 35-40 | Hierba alta (oculto) | Niebla |
| Greedent | 35-40 | Hierba alta (oculto) | Árboles que se mueven |
| Cherubi | 35-40 | Hierba alta (oculto) | Árboles que se mueven |
| Magikarp | 35-40 | Hierba alta (oculto) | Pesca |
| Octillery | 35-40 | Hierba alta (oculto) | Pesca |
| Wishiwashi | 35-40 | Hierba alta (oculto) | Pesca |
| Gyarados | 35-40 | Hierba alta (oculto) | Pesca |

### Lago Milotic (sur) (lugar 134, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Machop | 11-13 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Nieve, Ventisca, Niebla |
| Corphish | 11-13 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Nieve, Ventisca, Niebla |
| Wingull | 11-13 | Hierba alta (oculto) | Normal, Lluvia |
| Tympole | 11-13 | Hierba alta (oculto) | Normal, Lluvia, Tormenta de arena |
| Roselia | 11-13 | Hierba alta (oculto) | Nublado, Sol abrasador |
| Tyrogue | 11-13 | Hierba alta (oculto) | Nublado |
| Electrike | 11-13 | Hierba alta (oculto) | Tormenta |
| Joltik | 11-13 | Hierba alta (oculto) | Tormenta |
| Baltoy | 11-13 | Hierba alta (oculto) | Sol abrasador, Tormenta de arena |
| Nincada | 11-13 | Hierba alta (oculto) | Sol abrasador, Tormenta de arena |
| Vulpix | 11-13 | Hierba alta (oculto) | Sol abrasador |
| Snorunt | 11-13 | Hierba alta (oculto) | Nieve |
| Vanillite | 11-13 | Hierba alta (oculto) | Nieve |
| Klink | 11-13 | Hierba alta (oculto) | Ventisca |
| Snover | 11-13 | Hierba alta (oculto) | Ventisca |
| Wooper | 11-13 | Hierba alta (oculto) | Tormenta de arena |
| Natu | 11-13 | Hierba alta (oculto) | Niebla |
| Ralts | 11-13 | Hierba alta (oculto) | Niebla |
| Magikarp | 11-13 | Hierba alta (oculto) | Pesca |
| Remoraid | 11-13 | Hierba alta (oculto) | Pesca |
| Barboach | 11-13 | Hierba alta (oculto) | Pesca |
| Pyukumuku | 11-13 | Hierba alta (oculto) | Pesca |

### Silla del Gigante (lugar 136, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Bewear | 30-35 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Bronzor | 30-35 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Diggersby | 30-35 | Hierba alta (oculto) | Normal |
| Tranquill | 30-35 | Hierba alta (oculto) | Normal |
| Onix | 30-35 | Hierba alta (oculto) | Normal, Nublado, Sol abrasador, Tormenta de arena |
| Machoke | 30-35 | Hierba alta (oculto) | Nublado |
| Haunter | 30-35 | Hierba alta (oculto) | Nublado |
| Quagsire | 30-35 | Hierba alta (oculto) | Lluvia |
| Nuzleaf | 30-35 | Hierba alta (oculto) | Lluvia |
| Manectric | 30-35 | Hierba alta (oculto) | Tormenta |
| Crawdaunt | 30-35 | Hierba alta (oculto) | Tormenta |
| Dwebble | 30-35 | Hierba alta (oculto) | Sol abrasador, Tormenta de arena |
| Mudsdale | 30-35 | Hierba alta (oculto) | Sol abrasador, Tormenta de arena |
| Delibird | 30-35 | Hierba alta (oculto) | Nieve, Ventisca |
| Swinub | 30-35 | Hierba alta (oculto) | Nieve, Ventisca |
| Xatu | 30-35 | Hierba alta (oculto) | Niebla |
| Liepard | 30-35 | Hierba alta (oculto) | Niebla |
| Greedent | 30-35 | Hierba alta (oculto) | Árboles que se mueven |
| Cherubi | 30-35 | Hierba alta (oculto) | Árboles que se mueven |
| Shellder | 30-35 | Hierba alta (oculto) | Pesca |
| Pyukumuku | 30-35 | Hierba alta (oculto) | Pesca |
| Gyarados | 30-35 | Hierba alta (oculto) | Pesca |
| Cloyster | 30-35 | Hierba alta (oculto) | Pesca |

### Lago Milotic (norte) (lugar 138, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Stunky | 14-16 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Tormenta de arena, Niebla |
| Stufful | 14-16 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Niebla |
| Pidove | 14-16 | Hierba alta (oculto) | Normal |
| Diggersby | 14-16 | Hierba alta (oculto) | Normal |
| Machop | 14-16 | Hierba alta (oculto) | Nublado |
| Gastly | 14-16 | Hierba alta (oculto) | Nublado |
| Tympole | 14-16 | Hierba alta (oculto) | Lluvia |
| Grubbin | 14-16 | Hierba alta (oculto) | Lluvia, Tormenta |
| Joltik | 14-16 | Hierba alta (oculto) | Tormenta |
| Mudbray | 14-16 | Hierba alta (oculto) | Sol abrasador, Tormenta de arena |
| Baltoy | 14-16 | Hierba alta (oculto) | Sol abrasador, Tormenta de arena |
| Snorunt | 14-16 | Hierba alta (oculto) | Nieve |
| Snover | 14-16 | Hierba alta (oculto) | Nieve |
| Delibird | 14-15 | Hierba alta (oculto) | Ventisca |
| Snover | 14-15 | Hierba alta (oculto) | Ventisca |
| Stunky | 14-15 | Hierba alta (oculto) | Ventisca |
| Snorunt | 14-15 | Hierba alta (oculto) | Ventisca |
| Dwebble | 14-16 | Hierba alta (oculto) | Tormenta de arena |
| Natu | 14-16 | Hierba alta (oculto) | Niebla |
| Ralts | 14-16 | Hierba alta (oculto) | Niebla |
| Skwovet | 14-16 | Hierba alta (oculto) | Árboles que se mueven |
| Cherubi | 14-16 | Hierba alta (oculto) | Árboles que se mueven |
| Magikarp | 14-16 | Hierba alta (oculto) | Pesca |
| Barboach | 14-16 | Hierba alta (oculto) | Pesca |
| Basculin | 14-16 | Hierba alta (oculto) | Pesca |

### Ruta 3 (lugar 28, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Rookidee | 8-13 | Hierba alta (oculto) | Normal |
| Machop | 8-13 | Hierba alta (oculto) | Normal |
| Pancham | 8-13 | Hierba alta (oculto) | Normal |
| Mudbray | 8-13 | Hierba alta (oculto) | Normal |
| Klink | 8-13 | Hierba alta (oculto) | Normal |
| Sizzlipede | 8-13 | Hierba alta (oculto) | Normal |
| Skwovet | 8-13 | Hierba alta (oculto) | Árboles que se mueven |
| Cherubi | 8-13 | Hierba alta (oculto) | Árboles que se mueven |

### Ribera de Pistón (lugar 140, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Corvisquire | 26-28 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Sigilyph | 26-28 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Noctowl | 26-28 | Hierba alta (oculto) | Normal, Nublado, Sol abrasador, Nieve, Tormenta de arena, Niebla |
| Eldegoss | 26-28 | Hierba alta (oculto) | Normal |
| Dubwool | 26-28 | Hierba alta (oculto) | Normal, Nublado |
| Skorupi | 26-28 | Hierba alta (oculto) | Nublado |
| Karrablast | 26-28 | Hierba alta (oculto) | Lluvia |
| Binacle | 26-28 | Hierba alta (oculto) | Lluvia |
| Shelmet | 26-28 | Hierba alta (oculto) | Lluvia |
| Shellos (forma 1) | 26-28 | Hierba alta (oculto) | Tormenta |
| Wimpod | 26-28 | Hierba alta (oculto) | Tormenta |
| Boltund | 26-28 | Hierba alta (oculto) | Tormenta |
| Rhyhorn | 26-28 | Hierba alta (oculto) | Sol abrasador, Tormenta de arena |
| Litwick | 26-28 | Hierba alta (oculto) | Sol abrasador |
| Sneasel | 26-28 | Hierba alta (oculto) | Nieve, Ventisca |
| Vanillite | 26-28 | Hierba alta (oculto) | Nieve |
| Pawniard | 26-28 | Hierba alta (oculto) | Ventisca |
| Ferroseed | 26-28 | Hierba alta (oculto) | Ventisca |
| Onix | 26-28 | Hierba alta (oculto) | Tormenta de arena |
| Espurr | 26-28 | Hierba alta (oculto) | Niebla |
| Elgyem | 26-28 | Hierba alta (oculto) | Niebla |
| Greedent | 26-28 | Hierba alta (oculto) | Árboles que se mueven |
| Skwovet | 26-28 | Hierba alta (oculto) | Árboles que se mueven |
| Cherubi | 26-28 | Hierba alta (oculto) | Árboles que se mueven |
| Arrokuda | 26-28 | Hierba alta (oculto) | Pesca |
| Basculin | 26-28 | Hierba alta (oculto) | Pesca |
| Barraskewda | 26-28 | Hierba alta (oculto) | Pesca |
| Mareanie | 26-28 | Hierba alta (oculto) | Pesca |

### Valle Entrepuentes (lugar 142, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Thievul | 26-28 | Hierba alta (oculto) | Normal, Nublado, Sol abrasador, Nieve, Niebla |
| Wobbuffet | 26-28 | Hierba alta (oculto) | Normal |
| Liepard | 26-28 | Hierba alta (oculto) | Normal |
| Inkay | 26-28 | Hierba alta (oculto) | Normal, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena |
| Palpitoad | 26-28 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Ferroseed | 26-28 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Togepi | 26-28 | Hierba alta (oculto) | Normal, Nublado, Niebla |
| Karrablast | 26-28 | Hierba alta (oculto) | Nublado |
| Diggersby | 26-28 | Hierba alta (oculto) | Nublado |
| Shelmet | 26-28 | Hierba alta (oculto) | Nublado |
| Binacle | 26-28 | Hierba alta (oculto) | Lluvia, Tormenta |
| Shellos (forma 1) | 26-28 | Hierba alta (oculto) | Lluvia, Tormenta |
| Wimpod | 26-28 | Hierba alta (oculto) | Lluvia |
| Noibat | 26-28 | Hierba alta (oculto) | Tormenta |
| Litwick | 26-28 | Hierba alta (oculto) | Sol abrasador, Niebla |
| Carkol | 26-28 | Hierba alta (oculto) | Sol abrasador |
| Sneasel | 26-28 | Hierba alta (oculto) | Nieve, Ventisca |
| Vanillite | 26-28 | Hierba alta (oculto) | Nieve |
| Cubchoo | 26-28 | Hierba alta (oculto) | Ventisca |
| Mawile | 26-28 | Hierba alta (oculto) | Ventisca |
| Rhyhorn | 26-28 | Hierba alta (oculto) | Tormenta de arena |
| Rufflet | 26-28 | Hierba alta (oculto) | Tormenta de arena |
| Sudowoodo | 26-28 | Hierba alta (oculto) | Tormenta de arena |
| Milcery | 26-28 | Hierba alta (oculto) | Niebla |
| Elgyem | 26-28 | Hierba alta (oculto) | Niebla |
| Greedent | 26-28 | Hierba alta (oculto) | Árboles que se mueven |
| Cherubi | 26-28 | Hierba alta (oculto) | Árboles que se mueven |
| Drednaw | 26-28 | Hierba alta (oculto) | Pesca |
| Lanturn | 26-28 | Hierba alta (oculto) | Pesca |
| Qwilfish | 26-28 | Hierba alta (oculto) | Pesca |
| Gyarados | 26-28 | Hierba alta (oculto) | Pesca |
| Magikarp | 26-28 | Hierba alta (oculto) | Pesca |

### Ruta 4 (lugar 32, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Meowth (forma 2) | 13-15 | Hierba alta (oculto) | Normal |
| Wooloo | 13-15 | Hierba alta (oculto) | Normal |
| Milcery | 13-15 | Hierba alta (oculto) | Normal |
| Joltik | 13-15 | Hierba alta (oculto) | Normal |
| Cutiefly | 13-15 | Hierba alta (oculto) | Normal |
| Budew | 13-15 | Hierba alta (oculto) | Normal |
| Ferroseed | 13-15 | Hierba alta (oculto) | Normal |
| Skwovet | 13-15 | Hierba alta (oculto) | Árboles que se mueven |
| Magikarp | 13-15 | Hierba alta (oculto) | Pesca |
| Chewtle | 13-15 | Hierba alta (oculto) | Pesca |
| Goldeen | 13-15 | Hierba alta (oculto) | Pesca |

### Bosque Oniria (lugar 8, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Skwovet | 2-3 | Hierba alta (oculto) | Normal |
| Rookidee | 2-3 | Hierba alta (oculto) | Normal |
| Hoothoot | 2-3 | Hierba alta (oculto) | Normal |
| Blipbug | 2-3 | Hierba alta (oculto) | Normal |
| Grubbin | 2-3 | Hierba alta (oculto) | Normal |

### Ciudad Pistón (lugar 20, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Magikarp | 7-11 | Solo pesca | Pesca |
| Chewtle | 7-11 | Solo pesca | Pesca |
| Barboach | 7-11 | Solo pesca | Pesca |

### Ruta 5 (lugar 40, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Dottler | 16-18 | Hierba alta (oculto) | Normal |
| Espurr | 16-18 | Hierba alta (oculto) | Normal |
| Nuzleaf | 16-18 | Hierba alta (oculto) | Normal |
| Swirlix | 16-18 | Hierba alta (oculto) | Normal |
| Dewpider | 16-18 | Hierba alta (oculto) | Normal |
| Applin | 16-18 | Hierba alta (oculto) | Normal |
| Nincada | 16-18 | Hierba alta (oculto) | Normal |
| Skwovet | 16-18 | Hierba alta (oculto) | Árboles que se mueven |
| Magikarp | 16-18 | Hierba alta (oculto) | Pesca |
| Chewtle | 16-18 | Hierba alta (oculto) | Pesca |
| Goldeen | 16-18 | Hierba alta (oculto) | Pesca |

### Pueblo Amura (lugar 44, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Arrokuda | 20-24 | Solo pesca | Pesca |
| Chewtle | 20-24 | Solo pesca | Pesca |
| Chinchou | 20-24 | Solo pesca | Pesca |
| Basculin | 20-24 | Solo pesca | Pesca |
| Wishiwashi | 20-24 | Solo pesca | Pesca |

### Mina de Galar n.º 2 (lugar 54, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Binacle | 20-24 | Hierba alta (oculto) | Normal |
| Wimpod | 20-24 | Hierba alta (oculto) | Normal |
| Noibat | 20-24 | Hierba alta (oculto) | Normal |
| Scraggy | 20-24 | Hierba alta (oculto) | Normal |
| Shuckle | 20-24 | Hierba alta (oculto) | Normal |
| Shellos (forma 1) | 20-24 | Hierba alta (oculto) | Normal |
| Stunfisk (forma 1) | 20-24 | Hierba alta (oculto) | Normal |
| Chewtle | 20-24 | Hierba alta (oculto) | Normal, Pesca |
| Barboach | 20-24 | Hierba alta (oculto) | Pesca |
| Corphish | 20-24 | Hierba alta (oculto) | Pesca |

### Mina de Galar (lugar 30, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Rolycoly | 11-15 | Hierba alta (oculto) | Normal |
| Timburr | 11-15 | Hierba alta (oculto) | Normal |
| Diglett | 11-15 | Hierba alta (oculto) | Normal |
| Drilbur | 11-15 | Hierba alta (oculto) | Normal |
| Roggenrola | 11-15 | Hierba alta (oculto) | Normal |
| Woobat | 11-15 | Hierba alta (oculto) | Normal |

### Afueras de Pistón (lugar 52, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Scraggy | 21-24 | Hierba alta (oculto) | Normal |
| Roggenrola | 21-24 | Hierba alta (oculto) | Normal |
| Pawniard | 21-24 | Hierba alta (oculto) | Normal |
| Chewtle | 21-24 | Hierba alta (oculto) | Normal |
| Impidimp | 21-24 | Hierba alta (oculto) | Normal |

### Bosque Lumirinto (lugar 76, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Morgrem | 34-36 | Hierba alta (oculto) | Normal |
| Shiinotic | 34-36 | Hierba alta (oculto) | Normal |
| Hattrem | 34-36 | Hierba alta (oculto) | Normal |
| Sinistea | 34-36 | Hierba alta (oculto) | Normal |
| Phantump | 34-36 | Hierba alta (oculto) | Normal |
| Swirlix | 34-36 | Hierba alta (oculto) | Normal |
| Passimian | 34-36 | Hierba alta (oculto) | Normal |
| Indeedee | 34-36 | Hierba alta (oculto) | Normal |
| Sinistea (forma 1) | 34-36 | Hierba alta (oculto) | Normal |

### Ruta 6 (lugar 68, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Silicobra | 28-30 | Hierba alta (oculto) | Sol abrasador |
| Durant | 28-30 | Hierba alta (oculto) | Sol abrasador |
| Duskull | 28-30 | Hierba alta (oculto) | Sol abrasador |
| Skorupi | 28-30 | Hierba alta (oculto) | Sol abrasador |
| Hippopotas | 28-30 | Hierba alta (oculto) | Sol abrasador |
| Heatmor | 28-30 | Hierba alta (oculto) | Sol abrasador |
| Torkoal | 28-30 | Hierba alta (oculto) | Sol abrasador |
| Hawlucha | 28-30 | Hierba alta (oculto) | Sol abrasador |
| Greedent | 28-30 | Hierba alta (oculto) | Árboles que se mueven |
| Magikarp | 28-30 | Hierba alta (oculto) | Pesca |
| Drednaw | 28-30 | Hierba alta (oculto) | Pesca |
| Goldeen | 28-30 | Hierba alta (oculto) | Pesca |

### Ruta 7 (lugar 84, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Toxel | 36-40 | Hierba alta (oculto) | Normal |
| Karrablast | 36-40 | Hierba alta (oculto) | Normal |
| Corviknight | 36-40 | Hierba alta (oculto) | Normal |
| Liepard | 36-40 | Hierba alta (oculto) | Normal |
| Meowstic | 36-40 | Hierba alta (oculto) | Normal |
| Seismitoad | 36-40 | Hierba alta (oculto) | Normal |
| Shelmet | 36-40 | Hierba alta (oculto) | Normal |
| Greedent | 36-40 | Hierba alta (oculto) | Árboles que se mueven |

### Ruta 8 (lugar 86, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Sandaconda | 38-40 | Hierba alta (oculto) | Normal |
| Rhyhorn | 38-40 | Hierba alta (oculto) | Normal |
| Dusclops | 38-40 | Hierba alta (oculto) | Normal |
| Haunter | 38-40 | Hierba alta (oculto) | Normal |
| Bronzong | 38-40 | Hierba alta (oculto) | Normal |
| Hippowdon | 38-40 | Hierba alta (oculto) | Normal |
| Drapion | 38-40 | Hierba alta (oculto) | Normal |
| Falinks | 38-40 | Hierba alta (oculto) | Normal |

### Ruta 8 (lugar 88, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Snom | 38-41 | Hierba alta (oculto) | Nieve |
| Sneasel | 38-41 | Hierba alta (oculto) | Nieve |
| Snover | 38-41 | Hierba alta (oculto) | Nieve |
| Delibird | 38-41 | Hierba alta (oculto) | Nieve |
| Darumaka (forma 1) | 38-41 | Hierba alta (oculto) | Nieve |

### Ruta 9 (lugar 90, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Cramorant | 38-42 | Hierba alta (oculto) | Nieve |
| Kingler | 38-42 | Hierba alta (oculto) | Nieve |
| Pincurchin | 38-42 | Hierba alta (oculto) | Nieve |
| Octillery | 38-42 | Hierba alta (oculto) | Nieve, Pesca |
| Wishiwashi | 38-42 | Hierba alta (oculto) | Pesca |
| Pyukumuku | 38-42 | Hierba alta (oculto) | Pesca |

### Ruta 9 (lugar 92, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Cramorant | 39-43 | Hierba alta (oculto) | Nieve |
| Gastrodon (forma 1) | 39-43 | Hierba alta (oculto) | Nieve |
| Inkay | 39-43 | Hierba alta (oculto) | Nieve |
| Pincurchin | 39-43 | Hierba alta (oculto) | Nieve |
| Greedent | 39-43 | Hierba alta (oculto) | Árboles que se mueven |
| Mantyke | 39-43 | Hierba alta (oculto) | Pesca |
| Wailmer | 39-43 | Hierba alta (oculto) | Pesca |
| Mantine | 39-43 | Hierba alta (oculto) | Pesca |
| Wailord | 39-43 | Hierba alta (oculto) | Pesca |
| Lapras | 39-43 | Hierba alta (oculto) | Pesca |

### Ruta 9 (lugar 94, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Perrserker | 40-44 | Hierba alta (oculto) | Nublado |
| Thievul | 40-44 | Hierba alta (oculto) | Nublado |
| Liepard | 40-44 | Hierba alta (oculto) | Nublado |
| Morpeko | 40-44 | Hierba alta (oculto) | Nublado |
| Greedent | 40-44 | Hierba alta (oculto) | Árboles que se mueven |

### Ruta 10 (lugar 106, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Klang | 43-46 | Hierba alta (oculto) | Ventisca |
| Vanillish | 43-46 | Hierba alta (oculto) | Ventisca |
| Rhydon | 43-46 | Hierba alta (oculto) | Ventisca |
| Snom | 43-46 | Hierba alta (oculto) | Ventisca |
| Darumaka (forma 1) | 43-46 | Hierba alta (oculto) | Ventisca |

### Llanura Pétrea (lugar 144, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Gurdurr | 27-29 | Hierba alta (oculto) | Normal |
| Eldegoss | 27-29 | Hierba alta (oculto) | Normal |
| Ribombee | 27-29 | Hierba alta (oculto) | Normal, Nublado |
| Impidimp | 27-29 | Hierba alta (oculto) | Normal, Nublado |
| Cottonee | 27-29 | Hierba alta (oculto) | Nublado |
| Swirlix | 27-29 | Hierba alta (oculto) | Nublado |
| Barboach | 26-28 | Hierba alta (oculto) | Lluvia |
| Shellos (forma 1) | 26-28 | Hierba alta (oculto) | Lluvia |
| Pikachu | 26-28 | Hierba alta (oculto) | Lluvia |
| Impidimp | 26-28 | Hierba alta (oculto) | Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Toxel | 26-28 | Hierba alta (oculto) | Tormenta |
| Applin | 26-28 | Hierba alta (oculto) | Tormenta |
| Gurdurr | 26-28 | Hierba alta (oculto) | Tormenta, Sol abrasador, Nieve |
| Carkol | 26-28 | Hierba alta (oculto) | Sol abrasador |
| Drilbur | 26-28 | Hierba alta (oculto) | Sol abrasador, Tormenta de arena |
| Cubchoo | 26-28 | Hierba alta (oculto) | Nieve, Ventisca |
| Sneasel | 26-28 | Hierba alta (oculto) | Nieve, Ventisca |
| Pawniard | 26-28 | Hierba alta (oculto) | Ventisca |
| Rhyhorn | 26-28 | Hierba alta (oculto) | Tormenta de arena |
| Boldore | 26-28 | Hierba alta (oculto) | Tormenta de arena |
| Shuckle | 26-28 | Hierba alta (oculto) | Tormenta de arena |
| Thievul | 26-28 | Hierba alta (oculto) | Niebla |
| Dottler | 26-28 | Hierba alta (oculto) | Niebla |
| Togetic | 26-28 | Hierba alta (oculto) | Niebla |
| Greedent | 26-28 | Hierba alta (oculto) | Árboles que se mueven |
| Cherubi | 26-28 | Hierba alta (oculto) | Árboles que se mueven |

### Cuenca Polvorienta (lugar 146, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Eldegoss | 40-45 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Tormenta de arena, Niebla |
| Dubwool | 40-45 | Hierba alta (oculto) | Normal |
| Applin | 40-45 | Hierba alta (oculto) | Normal |
| Hattrem | 40-45 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Ventisca, Tormenta de arena, Niebla |
| Skuntank | 40-45 | Hierba alta (oculto) | Nublado |
| Roselia | 40-45 | Hierba alta (oculto) | Nublado |
| Pelipper | 40-45 | Hierba alta (oculto) | Lluvia |
| Barbaracle | 40-45 | Hierba alta (oculto) | Lluvia |
| Drednaw | 40-45 | Hierba alta (oculto) | Tormenta |
| Boltund | 40-45 | Hierba alta (oculto) | Tormenta |
| Charjabug | 40-45 | Hierba alta (oculto) | Tormenta |
| Rhydon | 40-45 | Hierba alta (oculto) | Sol abrasador |
| Stunfisk (forma 1) | 40-45 | Hierba alta (oculto) | Sol abrasador |
| Coalossal | 40-45 | Hierba alta (oculto) | Sol abrasador |
| Mudsdale | 40-45 | Hierba alta (oculto) | Sol abrasador |
| Piloswine | 40-45 | Hierba alta (oculto) | Nieve |
| Abomasnow | 40-45 | Hierba alta (oculto) | Nieve |
| Corviknight | 40-45 | Hierba alta (oculto) | Nieve |
| Gurdurr | 40-45 | Hierba alta (oculto) | Nieve |
| Bronzong | 40-45 | Hierba alta (oculto) | Ventisca |
| Klang | 40-45 | Hierba alta (oculto) | Ventisca |
| Ferrothorn | 40-45 | Hierba alta (oculto) | Ventisca |
| Dugtrio | 40-45 | Hierba alta (oculto) | Tormenta de arena |
| Sudowoodo | 40-45 | Hierba alta (oculto) | Tormenta de arena |
| Meowstic | 40-45 | Hierba alta (oculto) | Niebla |
| Gardevoir | 40-45 | Hierba alta (oculto) | Niebla |
| Barraskewda | 40-45 | Hierba alta (oculto) | Pesca |
| Lanturn | 40-45 | Hierba alta (oculto) | Pesca |
| Qwilfish | 40-45 | Hierba alta (oculto) | Pesca |
| Gyarados | 40-45 | Hierba alta (oculto) | Pesca |

### Espejo del Gigante (lugar 148, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Koffing | 27-29 | Hierba alta (oculto) | Normal, Nublado |
| Skorupi | 27-29 | Hierba alta (oculto) | Normal, Nublado |
| Dottler | 27-29 | Hierba alta (oculto) | Normal, Nublado |
| Machop | 27-29 | Hierba alta (oculto) | Normal, Nublado |
| Budew | 27-29 | Hierba alta (oculto) | Normal |
| Roselia | 27-29 | Hierba alta (oculto) | Nublado |
| Shellos (forma 1) | 26-28 | Hierba alta (oculto) | Lluvia |
| Skorupi | 26-28 | Hierba alta (oculto) | Lluvia, Tormenta, Sol abrasador |
| Koffing | 26-28 | Hierba alta (oculto) | Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Machop | 26-28 | Hierba alta (oculto) | Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Dottler | 26-28 | Hierba alta (oculto) | Lluvia, Tormenta de arena |
| Joltik | 26-28 | Hierba alta (oculto) | Tormenta |
| Applin | 26-28 | Hierba alta (oculto) | Tormenta |
| Diglett | 26-28 | Hierba alta (oculto) | Sol abrasador |
| Torkoal | 26-28 | Hierba alta (oculto) | Sol abrasador |
| Swinub | 26-28 | Hierba alta (oculto) | Nieve, Ventisca |
| Cubchoo | 26-28 | Hierba alta (oculto) | Nieve, Ventisca |
| Snover | 26-28 | Hierba alta (oculto) | Nieve, Ventisca |
| Hippowdon | 26-28 | Hierba alta (oculto) | Tormenta de arena |
| Diggersby | 26-28 | Hierba alta (oculto) | Tormenta de arena |
| Impidimp | 26-28 | Hierba alta (oculto) | Niebla |
| Milcery | 26-28 | Hierba alta (oculto) | Niebla |
| Mimikyu | 26-28 | Hierba alta (oculto) | Niebla |
| Greedent | 26-28 | Hierba alta (oculto) | Árboles que se mueven |
| Cherubi | 26-28 | Hierba alta (oculto) | Árboles que se mueven |
| Drednaw | 26-28 | Hierba alta (oculto) | Pesca |
| Mareanie | 26-28 | Hierba alta (oculto) | Pesca |
| Chinchou | 26-28 | Hierba alta (oculto) | Pesca |
| Gyarados | 26-28 | Hierba alta (oculto) | Pesca |

### Cornisa de Artejo (lugar 150, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Espurr | 28-30 | Hierba alta (oculto) | Normal, Nublado, Tormenta, Sol abrasador, Nieve, Tormenta de arena, Niebla |
| Inkay | 28-30 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Sol abrasador, Nieve, Ventisca, Niebla |
| Corvisquire | 28-30 | Hierba alta (oculto) | Normal |
| Dubwool | 28-30 | Hierba alta (oculto) | Normal |
| Klink | 28-30 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Machoke | 28-30 | Hierba alta (oculto) | Nublado |
| Thievul | 28-30 | Hierba alta (oculto) | Nublado |
| Hawlucha | 28-30 | Hierba alta (oculto) | Nublado |
| Pelipper | 28-30 | Hierba alta (oculto) | Lluvia |
| Shelmet | 28-30 | Hierba alta (oculto) | Lluvia |
| Karrablast | 28-30 | Hierba alta (oculto) | Lluvia, Tormenta |
| Toxel | 28-30 | Hierba alta (oculto) | Tormenta |
| Charjabug | 28-30 | Hierba alta (oculto) | Tormenta |
| Growlithe | 28-30 | Hierba alta (oculto) | Sol abrasador |
| Baltoy | 28-30 | Hierba alta (oculto) | Sol abrasador |
| Swinub | 28-30 | Hierba alta (oculto) | Nieve |
| Delibird | 28-30 | Hierba alta (oculto) | Nieve |
| Snorunt | 28-30 | Hierba alta (oculto) | Ventisca |
| Vanillite | 28-30 | Hierba alta (oculto) | Ventisca |
| Honedge | 28-30 | Hierba alta (oculto) | Ventisca |
| Dugtrio | 28-30 | Hierba alta (oculto) | Tormenta de arena |
| Dwebble | 28-30 | Hierba alta (oculto) | Tormenta de arena |
| Drilbur | 28-30 | Hierba alta (oculto) | Tormenta de arena |
| Hatenna | 28-30 | Hierba alta (oculto) | Niebla |
| Impidimp | 28-30 | Hierba alta (oculto) | Niebla |
| Greedent | 28-30 | Hierba alta (oculto) | Árboles que se mueven |
| Cherubi | 28-30 | Hierba alta (oculto) | Árboles que se mueven |

### Gorro del Gigante (lugar 152, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Nuzleaf | 27-29 | Hierba alta (oculto) | Normal |
| Stunky | 27-29 | Hierba alta (oculto) | Normal |
| Dottler | 27-29 | Hierba alta (oculto) | Normal, Nublado |
| Eldegoss | 27-29 | Hierba alta (oculto) | Normal, Nublado |
| Munna | 27-29 | Hierba alta (oculto) | Nublado |
| Karrablast | 27-29 | Hierba alta (oculto) | Nublado |
| Palpitoad | 26-28 | Hierba alta (oculto) | Lluvia |
| Shellos (forma 1) | 26-28 | Hierba alta (oculto) | Lluvia, Tormenta |
| Dottler | 26-28 | Hierba alta (oculto) | Lluvia, Tormenta, Nieve, Ventisca, Tormenta de arena, Niebla |
| Eldegoss | 26-28 | Hierba alta (oculto) | Lluvia, Niebla |
| Joltik | 26-28 | Hierba alta (oculto) | Tormenta |
| Toxel | 26-28 | Hierba alta (oculto) | Tormenta |
| Golett | 26-28 | Hierba alta (oculto) | Sol abrasador, Tormenta de arena |
| Drilbur | 26-28 | Hierba alta (oculto) | Sol abrasador, Tormenta de arena |
| Baltoy | 26-28 | Hierba alta (oculto) | Sol abrasador |
| Dugtrio | 26-28 | Hierba alta (oculto) | Sol abrasador |
| Snover | 26-28 | Hierba alta (oculto) | Nieve |
| Snorunt | 26-28 | Hierba alta (oculto) | Nieve, Ventisca |
| Delibird | 26-28 | Hierba alta (oculto) | Nieve, Ventisca |
| Pawniard | 26-28 | Hierba alta (oculto) | Ventisca |
| Mudbray | 26-28 | Hierba alta (oculto) | Tormenta de arena |
| Munna | 26-28 | Hierba alta (oculto) | Niebla |
| Duskull | 26-28 | Hierba alta (oculto) | Niebla |
| Greedent | 26-28 | Hierba alta (oculto) | Árboles que se mueven |
| Cherubi | 26-28 | Hierba alta (oculto) | Árboles que se mueven |
| Goldeen | 26-28 | Hierba alta (oculto) | Pesca |
| Krabby | 26-28 | Hierba alta (oculto) | Pesca |
| Corphish | 26-28 | Hierba alta (oculto) | Pesca |
| Gyarados | 26-28 | Hierba alta (oculto) | Pesca |

### Lago del Enfado (lugar 154, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Corviknight | 50-52 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Obstagoon | 50-52 | Hierba alta (oculto) | Normal, Nieve |
| Bewear | 50-52 | Hierba alta (oculto) | Normal |
| Orbeetle | 50-52 | Hierba alta (oculto) | Normal |
| Ditto | 50-52 | Hierba alta (oculto) | Normal |
| Skuntank | 50-52 | Hierba alta (oculto) | Nublado |
| Grimmsnarl | 50-52 | Hierba alta (oculto) | Nublado |
| Pangoro | 50-52 | Hierba alta (oculto) | Nublado |
| Falinks | 50-52 | Hierba alta (oculto) | Nublado |
| Dreepy | 50-52 | Hierba alta (oculto) | Nublado, Tormenta, Niebla |
| Jangmo-o | 50-52 | Hierba alta (oculto) | Nublado, Sol abrasador |
| Pelipper | 50-52 | Hierba alta (oculto) | Lluvia |
| Cramorant | 50-52 | Hierba alta (oculto) | Lluvia |
| Quagsire | 50-52 | Hierba alta (oculto) | Lluvia |
| Barbaracle | 50-52 | Hierba alta (oculto) | Lluvia |
| Deino | 50-52 | Hierba alta (oculto) | Lluvia |
| Boltund | 50-52 | Hierba alta (oculto) | Tormenta |
| Drednaw | 50-52 | Hierba alta (oculto) | Tormenta |
| Jellicent | 50-52 | Hierba alta (oculto) | Tormenta |
| Zweilous | 50-52 | Hierba alta (oculto) | Tormenta |
| Hakamo-o | 50-52 | Hierba alta (oculto) | Tormenta |
| Rhydon | 50-52 | Hierba alta (oculto) | Sol abrasador |
| Coalossal | 50-52 | Hierba alta (oculto) | Sol abrasador |
| Sandaconda | 50-52 | Hierba alta (oculto) | Sol abrasador |
| Turtonator | 50-52 | Hierba alta (oculto) | Sol abrasador |
| Stonjourner | 50-52 | Hierba alta (oculto) | Sol abrasador, Tormenta de arena |
| Snom | 50-52 | Hierba alta (oculto) | Nieve |
| Piloswine | 50-52 | Hierba alta (oculto) | Nieve |
| Mr. Mime (forma 1) | 50-52 | Hierba alta (oculto) | Nieve |
| Perrserker | 50-52 | Hierba alta (oculto) | Ventisca |
| Doublade | 50-52 | Hierba alta (oculto) | Ventisca |
| Togedemaru | 50-52 | Hierba alta (oculto) | Ventisca |
| Duraludon | 50-52 | Hierba alta (oculto) | Ventisca |
| Dugtrio | 50-52 | Hierba alta (oculto) | Tormenta de arena |
| Hippowdon | 50-52 | Hierba alta (oculto) | Tormenta de arena |
| Stunfisk (forma 1) | 50-52 | Hierba alta (oculto) | Tormenta de arena |
| Claydol | 50-52 | Hierba alta (oculto) | Niebla |
| Bronzong | 50-52 | Hierba alta (oculto) | Niebla |
| Indeedee | 50-52 | Hierba alta (oculto) | Niebla |
| Gardevoir | 50-52 | Hierba alta (oculto) | Niebla |
| Greedent | 50-52 | Hierba alta (oculto) | Árboles que se mueven |
| Cherubi | 50-52 | Hierba alta (oculto) | Árboles que se mueven |
| Barraskewda | 50-52 | Hierba alta (oculto) | Pesca |
| Lanturn | 50-52 | Hierba alta (oculto) | Pesca |
| Qwilfish | 50-52 | Hierba alta (oculto) | Pesca |
| Gyarados | 50-52 | Hierba alta (oculto) | Pesca |

### Ruta 2 (lugar 18, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Gossifleur | 37-40 | Hierba alta (oculto 2) | Normal |
| Purrloin | 37-40 | Hierba alta (oculto 2) | Normal |
| Seedot | 37-40 | Hierba alta (oculto 2) | Normal |
| Blipbug | 37-40 | Hierba alta (oculto 2) | Normal |
| Chewtle | 37-40 | Hierba alta (oculto 2) | Normal, Pesca |
| Magikarp | 37-40 | Hierba alta (oculto 2) | Pesca |
| Feebas | 37-40 | Hierba alta (oculto 2) | Pesca |

### Ruta 10 (lugar 106, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Vanillish | 44-46 | Hierba alta (oculto) | Ventisca |
| Abomasnow | 44-46 | Hierba alta (oculto) | Ventisca |
| Beartic | 44-46 | Hierba alta (oculto) | Ventisca |
| Snom | 44-46 | Hierba alta (oculto) | Ventisca |
| Darumaka (forma 1) | 44-46 | Hierba alta (oculto) | Ventisca |
| Stonjourner | 44-46 | Hierba alta (oculto) | Ventisca |

### Bosque Oniria (lugar 8, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Weezing (forma 1) | 45-47 | Hierba alta (oculto 2) | Normal |
| Munna | 45-47 | Hierba alta (oculto 2) | Normal |
| Corviknight | 45-47 | Hierba alta (oculto 2) | Normal |
| Orbeetle | 45-47 | Hierba alta (oculto 2) | Normal |
| Butterfree | 45-47 | Hierba alta (oculto 2) | Normal |
| Stunfisk (forma 1) | 45-47 | Hierba alta (oculto 2) | Normal |
| Whiscash | 45-47 | Hierba alta (oculto 2) | Pesca |
| Barboach | 45-47 | Hierba alta (oculto 2) | Pesca |
| Magikarp | 45-47 | Hierba alta (oculto 2) | Pesca |

### Prado Reverencia (lugar 164, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Blipbug | 13-18 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Buneary | 13-18 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Jigglypuff | 13-18 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Happiny | 13-18 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Inkay | 13-18 | Hierba alta (oculto) | Nublado |
| Krabby | 13-18 | Hierba alta (oculto) | Lluvia, Tormenta |
| Fomantis | 13-18 | Hierba alta (oculto) | Sol abrasador |
| Ralts | 13-18 | Hierba alta (oculto) | Niebla |
| Skwovet | 13-18 | Hierba alta (oculto) | Árboles que se mueven |
| Applin | 13-18 | Hierba alta (oculto) | Árboles que se mueven |
| Magikarp | 13-18 | Hierba alta (oculto) | Pesca |
| Remoraid | 13-18 | Hierba alta (oculto) | Pesca |
| Octillery | 13-18 | Hierba alta (oculto) | Pesca |

### Humedal Frescor (lugar 166, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Shelmet | 13-18 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Skorupi | 13-18 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Dunsparce | 13-18 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Happiny | 13-18 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Pawniard | 13-18 | Hierba alta (oculto) | Nublado |
| Corphish | 13-18 | Hierba alta (oculto) | Lluvia, Tormenta |
| Fomantis | 13-18 | Hierba alta (oculto) | Sol abrasador |
| Skwovet | 13-18 | Hierba alta (oculto) | Árboles que se mueven |
| Applin | 13-18 | Hierba alta (oculto) | Árboles que se mueven |
| Magikarp | 13-18 | Hierba alta (oculto) | Pesca |
| Barboach | 13-18 | Hierba alta (oculto) | Pesca |
| Whiscash | 13-18 | Hierba alta (oculto) | Pesca |

### Bosque Concentración (lugar 168, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Karrablast | 13-18 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Venipede | 13-18 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Foongus | 13-18 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Happiny | 13-18 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Pawniard | 13-18 | Hierba alta (oculto) | Nublado |
| Corphish | 13-18 | Hierba alta (oculto) | Lluvia, Tormenta |
| Fomantis | 13-18 | Hierba alta (oculto) | Sol abrasador |
| Silicobra | 13-18 | Hierba alta (oculto) | Tormenta de arena |
| Zorua | 13-18 | Hierba alta (oculto) | Niebla |
| Skwovet | 13-18 | Hierba alta (oculto) | Árboles que se mueven |
| Applin | 13-18 | Hierba alta (oculto) | Árboles que se mueven |
| Emolga | 13-18 | Hierba alta (oculto) | Árboles que se mueven |
| Magikarp | 13-18 | Hierba alta (oculto) | Pesca |
| Goldeen | 13-18 | Hierba alta (oculto) | Pesca |
| Arrokuda | 13-18 | Hierba alta (oculto) | Pesca |

### Playa Desafío (lugar 170, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Blipbug | 13-18 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Buneary | 13-18 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Jigglypuff | 13-18 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Happiny | 13-18 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Inkay | 13-18 | Hierba alta (oculto) | Nublado |
| Shinx | 13-18 | Hierba alta (oculto) | Lluvia, Tormenta |
| Fomantis | 13-18 | Hierba alta (oculto) | Sol abrasador |
| Skwovet | 13-18 | Hierba alta (oculto) | Árboles que se mueven |
| Applin | 13-18 | Hierba alta (oculto) | Árboles que se mueven |
| Magikarp | 13-18 | Hierba alta (oculto) | Pesca |
| Wishiwashi | 13-18 | Hierba alta (oculto) | Pesca |
| Dhelmise | 13-18 | Hierba alta (oculto) | Pesca |

### Ruta Desafío (lugar 174, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Blipbug | 19-24 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Roggenrola | 19-24 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Mienfoo | 19-24 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Happiny | 19-24 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Pawniard | 19-24 | Hierba alta (oculto) | Nublado |
| Shinx | 19-24 | Hierba alta (oculto) | Lluvia, Tormenta |
| Fletchling | 19-24 | Hierba alta (oculto) | Sol abrasador |
| Silicobra | 19-24 | Hierba alta (oculto) | Tormenta de arena |

### Cueva Tenacidad (lugar 176, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Magikarp | 16-21 | Solo pesca | Pesca |
| Shellder | 16-21 | Solo pesca | Pesca |
| Cloyster | 16-21 | Solo pesca | Pesca |

### Bahía Circular (lugar 178, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Blipbug | 19-24 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Clobbopus | 19-24 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Wingull | 19-24 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Happiny | 19-24 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Inkay | 19-24 | Hierba alta (oculto) | Nublado |
| Krabby | 19-24 | Hierba alta (oculto) | Lluvia, Tormenta |
| Fletchling | 19-24 | Hierba alta (oculto) | Sol abrasador |
| Drifloon | 19-24 | Hierba alta (oculto) | Niebla |
| Skwovet | 19-24 | Hierba alta (oculto) | Árboles que se mueven |
| Applin | 19-24 | Hierba alta (oculto) | Árboles que se mueven |
| Magikarp | 19-24 | Hierba alta (oculto) | Pesca |
| Shellder | 19-24 | Hierba alta (oculto) | Pesca |
| Cloyster | 19-24 | Hierba alta (oculto) | Pesca |

### Llano Entrenamiento (lugar 180, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Blipbug | 16-21 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Lillipup | 16-21 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Happiny | 16-21 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Tormenta de arena, Niebla |
| Inkay | 16-21 | Hierba alta (oculto) | Nublado |
| Shinx | 16-21 | Hierba alta (oculto) | Lluvia, Tormenta |
| Fomantis | 16-21 | Hierba alta (oculto) | Sol abrasador |
| Silicobra | 16-21 | Hierba alta (oculto) | Tormenta de arena |
| Skwovet | 16-21 | Hierba alta (oculto) | Árboles que se mueven |
| Applin | 16-21 | Hierba alta (oculto) | Árboles que se mueven |
| Magikarp | 16-21 | Hierba alta (oculto) | Pesca |
| Carvanha | 16-21 | Hierba alta (oculto) | Pesca |
| Sharpedo | 16-21 | Hierba alta (oculto) | Pesca |

### Mar Gimnástico (lugar 186, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Blipbug | 43-48 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Ditto | 43-48 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Exeggcute | 43-48 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Happiny | 43-48 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Skwovet | 43-48 | Hierba alta (oculto) | Árboles que se mueven |
| Applin | 43-48 | Hierba alta (oculto) | Árboles que se mueven |
| Magikarp | 43-48 | Hierba alta (oculto) | Pesca |
| Remoraid | 43-48 | Hierba alta (oculto) | Pesca |
| Octillery | 43-48 | Hierba alta (oculto) | Pesca |

### Mar Andana (lugar 188, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Blipbug | 43-48 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Exeggcute | 43-48 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Happiny | 43-48 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Skwovet | 43-48 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla, Árboles que se mueven |
| Applin | 43-48 | Hierba alta (oculto) | Árboles que se mueven |
| Flapple | 43-48 | Hierba alta (oculto) | Árboles que se mueven |
| Magikarp | 43-48 | Hierba alta (oculto) | Pesca |
| Wishiwashi | 43-48 | Hierba alta (oculto) | Pesca |

### Mar Islejos (lugar 190, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Blipbug | 43-48 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Wingull | 43-48 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Exeggcute | 43-48 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Happiny | 43-48 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Skwovet | 43-48 | Hierba alta (oculto) | Árboles que se mueven |
| Applin | 43-48 | Hierba alta (oculto) | Árboles que se mueven |
| Magikarp | 43-48 | Hierba alta (oculto) | Pesca |
| Wishiwashi | 43-48 | Hierba alta (oculto) | Pesca |

### Mar Meloso (lugar 192, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Magikarp | 43-48 | Solo pesca | Pesca |
| Wishiwashi | 43-48 | Solo pesca | Pesca |

### Isla Melosa (lugar 194, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Blipbug | 43-48 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Combee | 43-48 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Petilil | 43-48 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Happiny | 43-48 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Niebla |
| Magikarp | 43-48 | Hierba alta (oculto) | Pesca |
| Wishiwashi | 43-48 | Hierba alta (oculto) | Pesca |

### Campo Deslizante (lugar 204, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Mime Jr. | 60-65 | Hierba alta (oculto) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Snom | 60-65 | Hierba alta (oculto) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Smoochum | 60-65 | Hierba alta (oculto) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Swinub | 60-65 | Hierba alta (oculto) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Wooloo | 60-65 | Hierba alta (oculto) | Normal, Sol abrasador |
| Swablu | 60-65 | Hierba alta (oculto) | Nublado |
| Magby | 60-65 | Hierba alta (oculto) | Sol abrasador |
| Hatenna | 60-65 | Hierba alta (oculto) | Niebla |
| Gothita | 60-65 | Hierba alta (oculto) | Niebla |
| Skwovet | 60-65 | Hierba alta (oculto) | Árboles que se mueven |
| Greedent | 60-65 | Hierba alta (oculto) | Árboles que se mueven |

### Campo Bajocero (lugar 208, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Mime Jr. | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Snover | 60-65 | Hierba alta (oculto) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Smoochum | 60-65 | Hierba alta (oculto) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Wooloo | 60-65 | Hierba alta (oculto) | Normal, Sol abrasador |
| Swablu | 60-65 | Hierba alta (oculto) | Nublado |
| Magby | 60-65 | Hierba alta (oculto) | Sol abrasador |
| Vanillite | 60-65 | Hierba alta (oculto) | Nieve, Ventisca |
| Hatenna | 60-65 | Hierba alta (oculto) | Niebla |
| Gothita | 60-65 | Hierba alta (oculto) | Niebla |
| Skwovet | 60-65 | Hierba alta (oculto) | Árboles que se mueven |
| Greedent | 60-65 | Hierba alta (oculto) | Árboles que se mueven |

### Lecho del Gigante (lugar 210, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Mime Jr. | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Nidoran♂ | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Nidoran♀ | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Shelmet | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Wooloo | 60-65 | Hierba alta (oculto) | Normal, Sol abrasador |
| Swablu | 60-65 | Hierba alta (oculto) | Nublado |
| Dewpider | 60-65 | Hierba alta (oculto) | Lluvia, Tormenta |
| Elekid | 60-65 | Hierba alta (oculto) | Tormenta |
| Magby | 60-65 | Hierba alta (oculto) | Sol abrasador |
| Vanillite | 60-65 | Hierba alta (oculto) | Nieve, Ventisca |
| Hatenna | 60-65 | Hierba alta (oculto) | Niebla |
| Skwovet | 60-65 | Hierba alta (oculto) | Árboles que se mueven |
| Greedent | 60-65 | Hierba alta (oculto) | Árboles que se mueven |
| Magikarp | 60-65 | Hierba alta (oculto) | Pesca |
| Barboach | 60-65 | Hierba alta (oculto) | Pesca |
| Gyarados | 60-65 | Hierba alta (oculto) | Pesca |
| Whiscash | 60-65 | Hierba alta (oculto) | Pesca |
| Lileep | 60-65 | Hierba alta (oculto) | Pesca |
| Basculin | 60-65 | Hierba alta (oculto) | Pesca |

### Viejo Cementerio (lugar 212, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Mime Jr. | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Nidoran♂ | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Nidoran♀ | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Karrablast | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Sinistea | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Sinistea (forma 1) | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Phantump | 60-65 | Hierba alta (oculto) | Nublado |
| Dewpider | 60-65 | Hierba alta (oculto) | Lluvia, Tormenta |
| Elekid | 60-65 | Hierba alta (oculto) | Tormenta |
| Magby | 60-65 | Hierba alta (oculto) | Sol abrasador |
| Vanillite | 60-65 | Hierba alta (oculto) | Nieve, Ventisca |
| Hatenna | 60-65 | Hierba alta (oculto) | Niebla |

### Desfiladero Nevado (lugar 214, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Mime Jr. | 60-65 | Hierba alta (oculto) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Beldum | 60-65 | Hierba alta (oculto) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Snom | 60-65 | Hierba alta (oculto) | Normal, Nublado, Sol abrasador, Nieve, Ventisca, Niebla |
| Wooloo | 60-65 | Hierba alta (oculto) | Normal, Sol abrasador |
| Phantump | 60-65 | Hierba alta (oculto) | Nublado |
| Magby | 60-65 | Hierba alta (oculto) | Sol abrasador |
| Vanillite | 60-65 | Hierba alta (oculto) | Nieve, Ventisca |
| Magikarp | 60-65 | Hierba alta (oculto) | Pesca |
| Basculin | 60-65 | Hierba alta (oculto) | Pesca |
| Gyarados | 60-65 | Hierba alta (oculto) | Pesca |

### Suela del Gigante (lugar 222, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Mime Jr. | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Cufant | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Bronzor | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Sizzlipede | 60-65 | Hierba alta (oculto) | Normal, Sol abrasador |
| Phantump | 60-65 | Hierba alta (oculto) | Nublado |
| Dewpider | 60-65 | Hierba alta (oculto) | Lluvia, Tormenta |
| Elekid | 60-65 | Hierba alta (oculto) | Tormenta |
| Magby | 60-65 | Hierba alta (oculto) | Sol abrasador |
| Vanillite | 60-65 | Hierba alta (oculto) | Nieve, Ventisca |
| Hatenna | 60-65 | Hierba alta (oculto) | Niebla |
| Skwovet | 60-65 | Hierba alta (oculto) | Árboles que se mueven |
| Greedent | 60-65 | Hierba alta (oculto) | Árboles que se mueven |
| Magikarp | 60-65 | Hierba alta (oculto) | Pesca |
| Barboach | 60-65 | Hierba alta (oculto) | Pesca |
| Whiscash | 60-65 | Hierba alta (oculto) | Pesca |
| Gyarados | 60-65 | Hierba alta (oculto) | Pesca |
| Lileep | 60-65 | Hierba alta (oculto) | Pesca |
| Basculin | 60-65 | Hierba alta (oculto) | Pesca |

### Mar Gélido (lugar 226, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Mime Jr. | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Nieve, Ventisca, Niebla |
| Spheal | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Nieve, Ventisca, Niebla |
| Bergmite | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Nieve, Ventisca, Niebla |
| Dewpider | 60-65 | Hierba alta (oculto) | Lluvia, Tormenta |
| Elekid | 60-65 | Hierba alta (oculto) | Tormenta |
| Vanillite | 60-65 | Hierba alta (oculto) | Nieve, Ventisca |
| Hatenna | 60-65 | Hierba alta (oculto) | Niebla |
| Magikarp | 60-65 | Hierba alta (oculto) | Pesca |
| Basculin | 60-65 | Hierba alta (oculto) | Pesca |
| Gyarados | 60-65 | Hierba alta (oculto) | Pesca |
| Wailmer | 60-65 | Hierba alta (oculto) | Pesca |
| Dhelmise | 60-65 | Hierba alta (oculto) | Pesca |

### Encrucijada Tresvías (lugar 228, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Mime Jr. | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Bronzor | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Bergmite | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Niebla |
| Wooloo | 60-65 | Hierba alta (oculto) | Normal, Sol abrasador |
| Phantump | 60-65 | Hierba alta (oculto) | Nublado |
| Dewpider | 60-65 | Hierba alta (oculto) | Lluvia, Tormenta |
| Elekid | 60-65 | Hierba alta (oculto) | Tormenta |
| Magby | 60-65 | Hierba alta (oculto) | Sol abrasador |
| Vanillite | 60-65 | Hierba alta (oculto) | Nieve, Ventisca |
| Hatenna | 60-65 | Hierba alta (oculto) | Niebla |

### Lago Bolaguna (lugar 230, oculto)

| Pokémon | Niveles | Cómo | Tiempo |
|---|---|---|---|
| Mime Jr. | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Ventisca, Tormenta de arena, Niebla |
| Skwovet | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Niebla, Árboles que se mueven |
| Munchlax | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Niebla, Árboles que se mueven |
| Yamper | 60-65 | Hierba alta (oculto) | Normal, Nublado, Lluvia, Tormenta, Sol abrasador, Nieve, Niebla |
| Gossifleur | 60-65 | Hierba alta (oculto) | Normal, Sol abrasador |
| Cottonee | 60-65 | Hierba alta (oculto) | Normal, Lluvia |
| Dewpider | 60-65 | Hierba alta (oculto) | Lluvia, Tormenta |
| Elekid | 60-65 | Hierba alta (oculto) | Tormenta |
| Magby | 60-65 | Hierba alta (oculto) | Sol abrasador |
| Vanillite | 60-65 | Hierba alta (oculto) | Nieve |
| Hatenna | 60-65 | Hierba alta (oculto) | Niebla |
| Greedent | 60-65 | Hierba alta (oculto) | Árboles que se mueven |
| Magikarp | 60-65 | Hierba alta (oculto) | Pesca |
| Feebas | 60-65 | Hierba alta (oculto) | Pesca |
| Dratini | 60-65 | Hierba alta (oculto) | Pesca |
| Gyarados | 60-65 | Hierba alta (oculto) | Pesca |
| Basculin | 60-65 | Hierba alta (oculto) | Pesca |
| Barboach | 60-65 | Hierba alta (oculto) | Pesca |
| Whiscash | 60-65 | Hierba alta (oculto) | Pesca |

## 7. Encuentros fijos, regalos e intercambios

| Tipo | Pokémon | Nv. | Lugar | Movimientos | Gigamax | Solo Espada | Nota |
|---|---|---|---|---|---|---|---|
| fijo | Grookey | 5 | Pueblo Yarda |  |  |  | Grookey |
| fijo | Scorbunny | 5 | Pueblo Yarda |  |  |  | Scorbunny |
| fijo | Sobble | 5 | Pueblo Yarda |  |  |  | Sobble |
| fijo | Código Cero | 50 | Torre Batalla |  |  |  | Type: Null |
| fijo | Toxel | 1 | Ruta 5 |  |  |  | Toxel, Attack flawless |
| fijo | Dracozolt | 10 | Ruta 6 |  |  |  | Dracozolt @ Route 6 |
| fijo | Arctozolt | 10 | Ruta 6 |  |  |  | Arctozolt @ Route 6 |
| fijo | Dracovish | 10 | Ruta 6 |  |  |  | Dracovish @ Route 6 |
| fijo | Arctovish | 10 | Ruta 6 |  |  |  | Arctovish @ Route 6 |
| fijo | Charmander | 5 | Pueblo Yarda |  | sí |  | Charmander |
| fijo | Pikachu | 10 | Est. Área Silvestre |  | sí |  | Pikachu |
| fijo | Eevee | 10 | Est. Área Silvestre |  | sí |  | Eevee |
| fijo | Bulbasaur | 5 | Dojo Maestro |  | sí |  | Bulbasaur |
| fijo | Squirtle | 5 | Dojo Maestro |  | sí |  | Squirtle |
| fijo | Porygon | 25 | Dojo Maestro |  |  |  | Porygon |
| fijo | Kubfu | 10 | Dojo Maestro |  |  |  | Kubfu |
| fijo | Slowpoke | 10 | Prado Reverencia |  |  |  | Slowpoke |
| fijo | Rowlet | 5 | Prado Reverencia |  |  |  | Rowlet |
| fijo | Litten | 5 | Prado Reverencia |  |  |  | Litten |
| fijo | Popplio | 5 | Prado Reverencia |  |  |  | Popplio |
| fijo | Raichu (forma 1) | 30 | Prado Reverencia |  |  |  | Raichu-1 |
| fijo | Sandshrew (forma 1) | 5 | Prado Reverencia |  |  |  | Sandshrew-1 |
| fijo | Vulpix (forma 1) | 5 | Prado Reverencia |  |  |  | Vulpix-1 |
| fijo | Meowth (forma 1) | 5 | Prado Reverencia |  |  |  | Meowth-1 |
| fijo | Exeggutor (forma 1) | 30 | Prado Reverencia |  |  |  | Exeggutor-1 |
| fijo | Marowak (forma 1) | 30 | Prado Reverencia |  |  |  | Marowak-1 |
| fijo | Diglett (forma 1) | 20 | Prado Reverencia |  |  |  | Diglett-1 |
| fijo | Cosmog | 5 | Villa Helada |  |  |  | Cosmog |
| fijo | Poipole | 20 | Supernido Dinamax |  |  |  | Poipole |
| fijo | Glastrier | 75 | Templo Corona |  |  |  | Glastrier |
| fijo | Spectrier | 75 | Templo Corona |  |  |  | Spectrier |
| fijo | Eternatus | 60 | Corona de la Torre | Veneno X, Pulso Dragón, Lanzallamas, Cañón Dinamax |  |  | Eternatus-1 (reverts to form 0) |
| fijo | Vulpix | 24 | Estadio de Pistón |  |  |  | Vulpix at Motostoke Stadium |
| fijo | Litwick | 25 | Estadio de Pistón |  |  |  | Litwick at Motostoke Stadium |
| fijo | Sizzlipede | 25 | Estadio de Pistón |  |  |  | Sizzlipede at Motostoke Stadium |
| fijo | Stunfisk (forma 1) | 25 | Mina de Galar n.º 2 | Golpe Bajo, Eco Metálico, Desquite, Disparo Lodo |  |  | Stunfisk in Galar Mine No. 2 |
| fijo | Stunfisk (forma 1) | 48 | Bosque Oniria | Cepo, Agua Lodosa, Bote, Defensa Férrea |  |  | Stunfisk in the Slumbering Weald |
| fijo | Woobat | 16 | Mina de Galar | — |  |  | Woobat in Galar Mine |
| fijo | Carkol | 18 | Mina de Galar | Nitrocarga, Pulimento, Giro Rápido, Placaje |  |  | Carkol in Galar Mine |
| fijo | Drednaw | 24 | Mina de Galar n.º 2 | Tumba Rocas, Golpe Cabeza, Pistola Agua, Mordisco |  |  | Drednaw in Galar Mine No. 2 |
| fijo | Gastrodon (forma 1) | 50 | Mina de Galar n.º 2 | Danza Lluvia, Tierra Viva, Agua Lodosa, Poder Pasado |  |  | Gastrodon in Galar Mine No. 2 |
| fijo | Impidimp | 31 | Bosque Lumirinto | Tormento, Golpe Bajo, Contoneo, Buena Baza |  |  | Impidimp in Glimwood Tangle |
| fijo | Morgrem | 38 | Bosque Lumirinto | Irreverencia, Pulso Umbrío, Tormento, Golpe Bajo |  |  | Morgrem in Glimwood Tangle |
| fijo | Yamper | 8 | Ruta 2 | Agitacola, Placaje, Moflete Estático, — |  |  | Yamper on Route 2 |
| fijo | Drednaw | 50 | Ruta 2 | Hidroariete, Presa Maxilar, Contraataque, Tumba Rocas |  |  | Drednaw on Route 2 |
| fijo | Chewtle | 8 | Ruta 2 | Mordisco, Pistola Agua, —, — |  |  | Chewtle on Route 2 |
| fijo | Lapras | 55 | Ruta 2 | Hidrobomba, Danza Lluvia, Rayo Hielo, Golpe Cuerpo |  |  | Lapras on Route 2 |
| fijo | Obstagoon | 50 | Ruta 2 | Mofa, Contraataque, Obstrucción, Cara Susto |  |  | Obstagoon on Route 2 |
| fijo | Corvisquire | 18 | Ruta 3 | Chulería, Afilagarras, Ataque Furia, Picoteo |  |  | Corvisquire on Route 3 |
| fijo | Diglett | 17 | Ruta 4 | Terratemblor, Bofetón Lodo, Impresionar, Gruñido |  |  | Diglett on Route 4 |
| fijo | Eldegoss | 22 | Ruta 5 | Esporagodón, Canon, Hoja Afilada, Canto |  |  | Eldegoss on Route 5 |
| fijo | Crustle | 40 | Ruta 8 | Tijera X, Pedrada, Trampa Rocas, Avalancha |  |  | Crustle on Route 8 |
| fijo | Falinks | 40 | Ruta 8 | Bastión Final, Escaramuza, Inversión, Aguante |  |  | Falinks on Route 8 |
| fijo | Glalie | 55 | Ruta 9 | Liofilización, Frío Polar, Doble Equipo, Protección |  |  | Glalie on Route 9 |
| fijo | Grapploct | 50 | Ruta 9 | Octopresa, Reversión, Fuerza Bruta, Inversión |  |  | Grapploct on Route 9 (in Circhester Bay) |
| fijo | Corvisquire | 35 |  | Pico Taladro, Cara Susto, Mofa, Picoteo |  |  | new()     { Species = 822, Level = 35, Location =  -1, Moves = new(065,184,269,365) }, // Corvisquire |
| fijo | Beartic | 55 | Ruta 10 | Fuerza Bruta, Ventisca, Descanso, Frío Polar |  |  | Beartic on Route 10 |
| fijo | Abomasnow | 55 | Ruta 10 | Puño Hielo, Ventisca, Mazazo, Arraigo |  |  | Abomasnow on Route 10 |
| fijo | Crawdaunt | 50 | Pueblo Hoyuelo | Triturar, Danza Espada, Concha Filo, Tajo Umbrío |  |  | Crawdaunt in the town of Turffield |
| fijo | Onix | 26 | Pradera Radiante |  |  |  | Onix in the Rolling Fields |
| fijo | Ninjask | 15 | Pradera Radiante |  |  |  | Ninjask in the Rolling Fields |
| fijo | Diggersby | 15 | Pradera Radiante |  |  |  | Diggersby in the Rolling Fields |
| fijo | Dubwool | 65 | Pradera Radiante |  |  |  | Dubwool in the Rolling Fields |
| fijo | Vespiquen | 26 | Pradera Radiante |  |  |  | Vespiquen in the Rolling Fields |
| fijo | Pangoro | 32 | Pradera Radiante |  |  |  | Pangoro in the Rolling Fields |
| fijo | Roselia | 15 | Pradera Radiante |  |  |  | Roselia in the Rolling Fields |
| fijo | Mudsdale | 31 | Pradera Radiante |  |  |  | Mudsdale in the Rolling Fields |
| fijo | Manectric | 26 | Pradera Radiante |  |  |  | Manectric in the Rolling Fields |
| fijo | Pikachu | 15 | Pradera Radiante |  |  |  | Pikachu in the Rolling Fields |
| fijo | Diggersby | 26 | Pradera Radiante |  |  |  | Diggersby in the Rolling Fields |
| fijo | Kirlia | 26 | Pradera Radiante |  |  |  | Kirlia in the Rolling Fields |
| fijo | Gardevoir | 32 | Pradera Radiante |  |  |  | Gardevoir in the Rolling Fields |
| fijo | Mime Jr. | 15 | Pradera Radiante |  |  |  | Mime Jr. in the Rolling Fields |
| fijo | Piloswine | 33 | Pradera Radiante |  |  |  | Piloswine in the Rolling Fields |
| fijo | Piloswine | 33 | Pradera Radiante |  |  |  | Piloswine in the Rolling Fields |
| fijo | Crustle | 34 | Pradera Radiante |  |  |  | Crustle in the Rolling Fields |
| fijo | Haunter | 31 | Pradera Radiante |  |  |  | Haunter in the Rolling Fields |
| fijo | Pelipper | 26 | Pradera Radiante |  |  |  | Pelipper in the Rolling Fields, North Lake Miloch, East Lake Axewell |
| fijo | Bewear | 34 | Arboleda Claroscuro |  |  |  | Bewear in the Dappled Grove |
| fijo | Orbeetle | 65 | Arboleda Claroscuro |  |  |  | Orbeetle in the Dappled Grove |
| fijo | Vileplume | 36 | Arboleda Claroscuro |  |  |  | Vileplume in the Dappled Grove |
| fijo | Pangoro | 32 | Arboleda Claroscuro |  |  |  | Pangoro in the Dappled Grove |
| fijo | Seismitoad | 36 | Arboleda Claroscuro |  |  |  | Seismitoad in the Dappled Grove |
| fijo | Vanillish | 36 | Arboleda Claroscuro |  |  |  | Vanillish in the Dappled Grove |
| fijo | Claydol | 36 | Arboleda Claroscuro |  |  |  | Claydol in the Dappled Grove |
| fijo | Drifblim | 34 | Antigua Atalaya |  |  |  | Drifblim at Watchtower Ruins |
| fijo | Corviknight | 65 | Antigua Atalaya |  |  |  | Corviknight at Watchtower Ruins |
| fijo | Haunter | 34 | Antigua Atalaya |  |  |  | Haunter at Watchtower Ruins |
| fijo | Dusclops | 40 | Antigua Atalaya |  |  |  | Dusclops at Watchtower Ruins, West Lake Axewell |
| fijo | Glalie | 40 | Antigua Atalaya |  |  |  | Glalie at Watchtower Ruins, West Lake Axewell |
| fijo | Golurk | 40 | Antigua Atalaya |  |  |  | Golurk at Watchtower Ruins, West Lake Axewell |
| fijo | Garbodor | 36 | Lago Axew (este) |  |  |  | Garbodor at East Lake Axewell |
| fijo | Seaking | 46 | Lago Axew (este) |  |  |  | Seaking at East Lake Axewell |
| fijo | Pelipper | 46 | Lago Axew (este) |  |  |  | Pelipper at East Lake Axewell |
| fijo | Weezing (forma 1) | 65 | Lago Axew (este) |  |  |  | Weezing at East Lake Axewell |
| fijo | Piloswine | 36 | Lago Axew (este) |  |  |  | Piloswine at East Lake Axewell |
| fijo | Mudsdale | 36 | Lago Axew (este) |  |  |  | Mudsdale at East Lake Axewell |
| fijo | Bronzong | 36 | Lago Axew (este) |  |  |  | Bronzong at East Lake Axewell |
| fijo | Cloyster | 46 | Lago Axew (este) |  |  |  | Cloyster at East/West Lake Axewell |
| fijo | Vanilluxe | 47 | Lago Axew (este) |  |  |  | Vanilluxe at North/East/South/West Lake Miloch/Axewell, Bridge Field |
| fijo | Gyarados | 56 | Lago Axew (este) |  |  |  | Gyarados in East/West Lake Axewell, Bridge Field, Dusty Bowl |
| fijo | Xatu | 26 | Lago Axew (este) |  |  |  | Xatu at East Lake Axewell, North Lake Miloch |
| fijo | Jellicent | 46 | Lago Axew (este) |  |  |  | Jellicent at East Lake Axewell, North Lake Miloch, Lake of Outrage |
| fijo | Lanturn | 46 | Lago Axew (este) |  |  |  | Lanturn at East Lake Axewell, the Lake of Outrage |
| fijo | Quagsire | 15 | Lago Axew (oeste) |  |  |  | Quagsire at West Lake Axewell |
| fijo | Kingler | 28 | Lago Axew (oeste) |  |  |  | Kingler at West Lake Axewell |
| fijo | Diggersby | 15 | Lago Axew (oeste) |  |  |  | Diggersby at West Lake Axewell |
| fijo | Drednaw | 65 | Lago Axew (oeste) |  |  |  | Drednaw at West Lake Axewell |
| fijo | Pelipper | 28 | Lago Axew (oeste) |  |  |  | Pelipper at West Lake Axewell |
| fijo | Palpitoad | 28 | Lago Axew (oeste) |  |  |  | Palpitoad at West Lake Axewell |
| fijo | Diggersby | 28 | Lago Axew (oeste) |  |  |  | Diggersby at West Lake Axewell |
| fijo | Grapploct | 56 | Lago Axew (oeste) |  |  |  | Grapploct at West Lake Axewell |
| fijo | Jellicent | 46 | Lago Axew (oeste) |  |  |  | Jellicent at West Lake Axewell |
| fijo | Seaking | 46 | Lago Axew (oeste) |  |  |  | Seaking at West Lake Axewell, Bridge Field |
| fijo | Lapras | 56 | Lago Axew (oeste) |  |  |  | Lapras at North/East/South Lake Miloch/Axewell, the Lake of Outrage |
| fijo | Haxorus | 60 | Ojo de Axew |  |  |  | Haxorus on Axew's Eye |
| fijo | Cramorant | 65 | Ojo de Axew |  |  |  | Cramorant on Axew's Eye |
| fijo | Seismitoad | 60 | Ojo de Axew |  |  |  | Seismitoad on Axew's Eye |
| fijo | Abomasnow | 60 | Ojo de Axew |  |  |  | Abomasnow on Axew's Eye |
| fijo | Machoke | 26 | Lago Milotic (sur) |  |  |  | Machoke at South Lake Miloch |
| fijo | Thievul | 65 | Lago Milotic (sur) |  |  |  | Thievul at South Lake Miloch |
| fijo | Seaking | 46 | Lago Milotic (sur) |  |  |  | Seaking at South Lake Miloch |
| fijo | Skuntank | 34 | Lago Milotic (sur) |  |  |  | Skuntank at South Lake Miloch |
| fijo | Kingler | 31 | Lago Milotic (sur) |  |  |  | Kingler at South Lake Miloch |
| fijo | Crawdaunt | 31 | Lago Milotic (sur) |  |  |  | Crawdaunt at South Lake Miloch |
| fijo | Lanturn | 46 | Lago Milotic (sur) |  |  |  | Lanturn at South Lake Miloch |
| fijo | Octillery | 46 | Lago Milotic (sur) |  |  |  | Octillery at South Lake Miloch |
| fijo | Whiscash | 46 | Lago Milotic (sur) |  |  |  | Whiscash at South Lake Miloch |
| fijo | Palpitoad | 34 | Lago Milotic (sur) |  |  |  | Palpitoad at South Lake Miloch |
| fijo | Crustle | 34 | Lago Milotic (sur) |  |  |  | Crustle at South Lake Miloch |
| fijo | Machoke | 31 | Lago Milotic (sur) |  |  |  | Machoke at South Lake Miloch |
| fijo | Drifblim | 31 | Lago Milotic (sur) |  |  |  | Drifblim at South Lake Miloch |
| fijo | Galvantula | 46 | Lago Milotic (sur) |  |  |  | Galvantula at South Lake Miloch |
| fijo | Drifblim | 46 | Lago Milotic (sur) |  |  |  | Drifblim at North/South Lake Miloch |
| fijo | Gyarados | 60 | Lago Milotic (sur) |  |  |  | Gyarados at North/South Lake Miloch, the Lake of Outrage |
| fijo | Jellicent | 46 | Lago Milotic (sur) |  |  |  | Jellicent at South Lake Miloch, Bridge Field |
| fijo | Milotic | 60 | Lago Milotic (sur) |  |  |  | Milotic at South Lake Miloch, the Lake of Outrage |
| fijo | Steelix | 50 | Silla del Gigante |  |  |  | Steelix near the Giant's Seat |
| fijo | Vikavolt | 46 | Silla del Gigante |  |  |  | Vikavolt near the Giant's Seat |
| fijo | Rhydon | 46 | Silla del Gigante |  |  |  | Rhydon near the Giant's Seat |
| fijo | Bisharp | 52 | Silla del Gigante |  |  |  | Bisharp near the Giant's Seat |
| fijo | Duraludon | 65 | Silla del Gigante |  |  |  | Duraludon near the Giant's Seat |
| fijo | Bronzong | 46 | Silla del Gigante |  |  |  | Bronzong near the Giant's Seat |
| fijo | Abomasnow | 46 | Silla del Gigante |  |  |  | Abomasnow near the Giant's Seat |
| fijo | Mudsdale | 46 | Silla del Gigante |  |  |  | Mudsdale near the Giant's Seat |
| fijo | Golurk | 46 | Silla del Gigante |  |  |  | Golurk near the Giant's Seat |
| fijo | Dusclops | 46 | Silla del Gigante |  |  |  | Dusclops near the Giant's Seat |
| fijo | Musharna | 46 | Silla del Gigante |  |  |  | Musharna near the Giant's Seat |
| fijo | Glalie | 46 | Silla del Gigante |  |  |  | Glalie near the Giant's Seat |
| fijo | Galvantula | 46 | Silla del Gigante |  |  |  | Galvantula near the Giant's Seat |
| fijo | Corviknight | 50 | Lago Milotic (norte) |  |  |  | Corviknight at North Lake Miloch |
| fijo | Liepard | 28 | Lago Milotic (norte) |  |  |  | Liepard at North Lake Miloch |
| fijo | Seaking | 46 | Lago Milotic (norte) |  |  |  | Seaking at North Lake Miloch |
| fijo | Lucario | 36 | Lago Milotic (norte) |  |  |  | Lucario at North Lake Miloch |
| fijo | Whiscash | 46 | Lago Milotic (norte) |  |  |  | Whiscash at North Lake Miloch |
| fijo | Boltund | 65 | Lago Milotic (norte) |  |  |  | Boltund at North Lake Miloch |
| fijo | Seismitoad | 36 | Lago Milotic (norte) |  |  |  | Seismitoad at North Lake Miloch |
| fijo | Skuntank | 36 | Lago Milotic (norte) |  |  |  | Skuntank at North Lake Miloch |
| fijo | Vanillish | 36 | Lago Milotic (norte) |  |  |  | Vanillish at North Lake Miloch |
| fijo | Drifblim | 36 | Lago Milotic (norte) |  |  |  | Drifblim at North Lake Miloch |
| fijo | Gyarados | 56 | Lago Milotic (norte) |  |  |  | Gyarados in North Lake Miloch, Lake of Outrage |
| fijo | Bisharp | 52 | Ribera de Pistón |  |  |  | Bisharp at the Motostoke Riverbank |
| fijo | Snorlax | 36 | Ribera de Pistón |  |  |  | Snorlax at the Motostoke Riverbank |
| fijo | Drapion | 40 | Ribera de Pistón |  |  |  | Drapion at the Motostoke Riverbank |
| fijo | Sigilyph | 36 | Ribera de Pistón |  |  |  | Sigilyph at the Motostoke Riverbank |
| fijo | Conkeldurr | 55 | Ribera de Pistón |  |  |  | Conkeldurr at the Motostoke Riverbank |
| fijo | Wailmer | 56 | Ribera de Pistón |  |  |  | Wailmer at the Motostoke Riverbank |
| fijo | Sigilyph | 40 | Ribera de Pistón |  |  |  | Sigilyph at the Motostoke Riverbank |
| fijo | Eldegoss | 65 | Ribera de Pistón |  |  |  | Eldegoss at the Motostoke Riverbank |
| fijo | Clefable | 36 | Ribera de Pistón |  |  |  | Clefable at the Motostoke Riverbank |
| fijo | Ribombee | 40 | Ribera de Pistón |  |  |  | Ribombee at the Motostoke Riverbank |
| fijo | Rhydon | 55 | Ribera de Pistón |  |  |  | Rhydon at the Motostoke Riverbank |
| fijo | Corviknight | 40 | Ribera de Pistón |  |  |  | Corviknight at the Motostoke Riverbank |
| fijo | Bewear | 40 | Ribera de Pistón |  |  |  | Bewear in Bridge Field, Motostoke Riverbank |
| fijo | Linoone (forma 1) | 40 | Ribera de Pistón |  |  |  | Linoone at the Motostoke Riverbank, Bridge Field |
| fijo | Garbodor | 40 | Valle Entrepuentes |  |  |  | Garbodor in Bridge Field |
| fijo | Pelipper | 46 | Valle Entrepuentes |  |  |  | Pelipper in Bridge Field |
| fijo | Ribombee | 40 | Valle Entrepuentes |  |  |  | Ribombee in Bridge Field |
| fijo | Gallade | 60 | Valle Entrepuentes |  |  |  | Gallade in Bridge Field |
| fijo | Beheeyem | 42 | Valle Entrepuentes |  |  |  | Beheeyem in Bridge Field |
| fijo | Noivern | 50 | Valle Entrepuentes |  |  |  | Noivern in Bridge Field |
| fijo | Seismitoad | 46 | Valle Entrepuentes |  |  |  | Seismitoad in Bridge Field |
| fijo | Golisopod | 50 | Valle Entrepuentes |  |  |  | Golisopod in Bridge Field |
| fijo | Bewear | 42 | Valle Entrepuentes |  |  |  | Bewear in Bridge Field |
| fijo | Greedent | 42 | Valle Entrepuentes |  |  |  | Greedent in Bridge Field |
| fijo | Obstagoon | 65 | Valle Entrepuentes |  |  |  | Obstagoon in Bridge Field |
| fijo | Seismitoad | 36 | Valle Entrepuentes |  |  |  | Seismitoad in Bridge Field |
| fijo | Beartic | 60 | Valle Entrepuentes |  |  |  | Beartic in Bridge Field |
| fijo | Weavile | 60 | Valle Entrepuentes |  |  |  | Weavile in Bridge Field |
| fijo | Musharna | 60 | Valle Entrepuentes |  |  |  | Musharna in Bridge Field |
| fijo | Bronzong | 42 | Valle Entrepuentes |  |  |  | Bronzong in Bridge Field |
| fijo | Claydol | 42 | Valle Entrepuentes |  |  |  | Claydol in Bridge Field |
| fijo | Drapion | 50 | Valle Entrepuentes |  |  |  | Drapion in Bridge Field |
| fijo | Noctowl | 50 | Valle Entrepuentes |  |  |  | Noctowl in Bridge Field |
| fijo | Bewear | 46 | Valle Entrepuentes |  |  |  | Bewear in Bridge Field |
| fijo | Pangoro | 42 | Valle Entrepuentes |  |  |  | Pangoro in Bridge Field |
| fijo | Vanilluxe | 50 | Valle Entrepuentes |  |  |  | Vanilluxe in Bridge Field |
| fijo | Rhydon | 50 | Valle Entrepuentes |  |  |  | Rhydon in Bridge Field |
| fijo | Mimikyu | 50 | Valle Entrepuentes |  |  |  | Mimikyu in Bridge Field |
| fijo | Ferrothorn | 40 | Valle Entrepuentes |  |  |  | Ferrothorn in Bridge Field, Stony Wilderness |
| fijo | Claydol | 42 | Llanura Pétrea |  |  |  | Claydol in the Stony Wilderness |
| fijo | Bronzong | 42 | Llanura Pétrea |  |  |  | Bronzong in Stony Wilderness |
| fijo | Dusknoir | 60 | Llanura Pétrea |  |  |  | Dusknoir in the Stony Wilderness |
| fijo | Golurk | 43 | Llanura Pétrea |  |  |  | Golurk in the Stony Wilderness |
| fijo | Sigilyph | 40 | Llanura Pétrea |  |  |  | Sigilyph in the Stony Wilderness |
| fijo | Crustle | 34 | Llanura Pétrea |  |  |  | Crustle in the Stony Wilderness |
| fijo | Rhydon | 41 | Llanura Pétrea |  |  |  | Rhydon in the Stony Wilderness |
| fijo | Tsareena | 36 | Llanura Pétrea |  |  |  | Tsareena in the Stony Wilderness |
| fijo | Grimmsnarl | 65 | Llanura Pétrea |  |  |  | Grimmsnarl in the Stony Wilderness |
| fijo | Unfezant | 40 | Llanura Pétrea |  |  |  | Unfezant in the Stony Wilderness |
| fijo | Araquanid | 34 | Llanura Pétrea |  |  |  | Araquanid in the Stony Wilderness |
| fijo | Mudsdale | 41 | Cuenca Polvorienta |  |  |  | Mudsdale in Dusty Bowl |
| fijo | Sudowoodo | 41 | Cuenca Polvorienta |  |  |  | Sudowoodo in Dusty Bowl |
| fijo | Bronzong | 41 | Cuenca Polvorienta |  |  |  | Bronzong in Dusty Bowl |
| fijo | Shuckle | 34 | Cuenca Polvorienta |  |  |  | Shuckle in Dusty Bowl |
| fijo | Flygon | 51 | Cuenca Polvorienta |  |  |  | Flygon in Dusty Bowl |
| fijo | Gigalith | 51 | Cuenca Polvorienta |  |  |  | Gigalith in Dusty Bowl |
| fijo | Sandaconda | 65 | Cuenca Polvorienta |  |  |  | Sandaconda in Dusty Bowl |
| fijo | Seismitoad | 41 | Cuenca Polvorienta |  |  |  | Seismitoad in Dusty Bowl |
| fijo | Skuntank | 41 | Cuenca Polvorienta |  |  |  | Skuntank in Dusty Bowl |
| fijo | Piloswine | 41 | Cuenca Polvorienta |  |  |  | Piloswine in Dusty Bowl |
| fijo | Dusclops | 41 | Cuenca Polvorienta |  |  |  | Dusclops in Dusty Bowl |
| fijo | Claydol | 41 | Cuenca Polvorienta |  |  |  | Claydol in Dusty Bowl |
| fijo | Barbaracle | 60 | Cuenca Polvorienta |  |  |  | Barbaracle in Dusty Bowl |
| fijo | Sigilyph | 51 | Cuenca Polvorienta |  |  |  | Sigilyph in Dusty Bowl |
| fijo | Golurk | 51 | Cuenca Polvorienta |  |  |  | Golurk in Dusty Bowl |
| fijo | Gastrodon (forma 1) | 56 | Cuenca Polvorienta |  |  |  | Gastrodon in Dusty Bowl, Giant's Mirror |
| fijo | Steelix | 50 | Espejo del Gigante |  |  |  | Steelix around the Giant's Mirror |
| fijo | Machamp | 60 | Espejo del Gigante |  |  |  | Machamp around the Giant's Mirror |
| fijo | Bellossom | 41 | Espejo del Gigante |  |  |  | Bellossom around the Giant's Mirror |
| fijo | Unfezant | 41 | Espejo del Gigante |  |  |  | Unfezant around the Giant's Mirror |
| fijo | Vileplume | 41 | Espejo del Gigante |  |  |  | Vileplume around the Giant's Mirror |
| fijo | Perrserker | 65 | Espejo del Gigante |  |  |  | Perrserker around the Giant's Mirror |
| fijo | Seismitoad | 60 | Espejo del Gigante |  |  |  | Seismitoad around the Giant's Mirror |
| fijo | Abomasnow | 60 | Espejo del Gigante |  |  |  | Abomasnow around the Giant's Mirror |
| fijo | Xatu | 41 | Espejo del Gigante |  |  |  | Xatu around the Giant's Mirror |
| fijo | Hawlucha | 36 | Cornisa de Artejo |  |  |  | Hawlucha on the Hammerlocke Hills |
| fijo | Gourgeist | 41 | Cornisa de Artejo |  |  |  | Gourgeist on the Hammerlocke Hills |
| fijo | Copperajah | 65 | Cornisa de Artejo |  |  |  | Copperajah on the Hammerlocke Hills |
| fijo | Klang | 46 | Cornisa de Artejo |  |  |  | Klang on the Hammerlocke Hills |
| fijo | Corviknight | 38 | Cornisa de Artejo |  |  |  | Corviknight on the Hammerlocke Hills |
| fijo | Vileplume | 41 | Cornisa de Artejo |  |  |  | Vileplume on the Hammerlocke Hills |
| fijo | Klinklang | 49 | Cornisa de Artejo |  |  |  | Klinklang on the Hammerlocke Hills |
| fijo | Roserade | 41 | Cornisa de Artejo |  |  |  | Roserade on the Hammerlocke Hills |
| fijo | Abomasnow | 41 | Cornisa de Artejo |  |  |  | Abomasnow on the Hammerlocke Hills |
| fijo | Liepard | 31 |  |  |  |  | new()     { Species = 510, Level = 31, Location =  -1, }, // Liepard |
| fijo | Golisopod | 60 | Gorro del Gigante |  |  |  | Golisopod near the Giant's Cap |
| fijo | Beartic | 60 | Gorro del Gigante |  |  |  | Beartic near the Giant's Cap |
| fijo | Excadrill | 46 | Gorro del Gigante |  |  |  | Excadrill near the Giant's Cap |
| fijo | Glalie | 46 | Gorro del Gigante |  |  |  | Glalie near the Giant's Cap |
| fijo | Seismitoad | 46 | Gorro del Gigante |  |  |  | Seismitoad near the Giant's Cap |
| fijo | Aegislash | 58 | Gorro del Gigante |  |  |  | Aegislash near the Giant's Cap |
| fijo | Gengar | 60 | Gorro del Gigante |  |  |  | Gengar near the Giant's Cap |
| fijo | Corviknight | 39 | Gorro del Gigante |  |  |  | Corviknight near the Giant's Cap |
| fijo | Cinccino | 46 | Gorro del Gigante |  |  |  | Cinccino near the Giant's Cap |
| fijo | Orbeetle | 41 | Gorro del Gigante |  |  |  | Orbeetle near the Giant's Cap |
| fijo | Drednaw | 36 | Gorro del Gigante |  |  |  | Drednaw near the Giant's Cap |
| fijo | Doublade | 56 | Gorro del Gigante |  |  |  | Doublade near the Giant's Cap |
| fijo | Coalossal | 65 | Gorro del Gigante |  |  |  | Coalossal near the Giant's Cap |
| fijo | Grapploct | 56 | Lago del Enfado |  |  |  | Grapploct at the Lake of Outrage |
| fijo | Gardevoir | 60 | Lago del Enfado |  |  |  | Gardevoir at the Lake of Outrage |
| fijo | Leafeon | 56 | Lago del Enfado |  |  |  | Leafeon at the Lake of Outrage |
| fijo | Seaking | 46 | Lago del Enfado |  |  |  | Seaking at Lake of Outrage |
| fijo | Hatterene | 65 | Lago del Enfado |  |  |  | Hatterene at the Lake of Outrage |
| fijo | Rhydon | 60 | Lago del Enfado |  |  |  | Rhydon at the Lake of Outrage |
| fijo | Chandelure | 60 | Lago del Enfado |  |  |  | Chandelure at the Lake of Outrage |
| fijo | Avalugg | 60 | Lago del Enfado |  |  |  | Avalugg at the Lake of Outrage |
| fijo | Shiinotic | 60 | Lago del Enfado |  |  |  | Shiinotic at the Lake of Outrage |
| fijo | Vaporeon | 56 | Lago del Enfado |  |  |  | Vaporeon at the Lake of Outrage |
| fijo | Jolteon | 56 | Lago del Enfado |  |  |  | Jolteon at the Lake of Outrage |
| fijo | Espeon | 56 | Lago del Enfado |  |  |  | Espeon at the Lake of Outrage |
| fijo | Glaceon | 56 | Lago del Enfado |  |  |  | Glaceon at the Lake of Outrage |
| fijo | Flareon | 56 | Lago del Enfado |  |  |  | Flareon at the Lake of Outrage |
| fijo | Umbreon | 56 | Lago del Enfado |  |  |  | Umbreon at the Lake of Outrage |
| fijo | Sylveon | 56 | Lago del Enfado |  |  |  | Sylveon at the Lake of Outrage |
| fijo | Slowpoke (forma 1) | 12 | Estación de Par |  |  |  | Slowpoke-1 at Wedgehurst Station |
| fijo | Wailord | 80 | Mar Gimnástico |  |  |  | Wailord in the Workout Sea |
| fijo | Toxapex | 20 | Prado Reverencia |  |  |  | Toxapex in the Fields of Honor |
| fijo | Kingler | 20 | Prado Reverencia |  |  |  | Kingler in the Fields of Honor |
| fijo | Drednaw | 20 | Prado Reverencia |  |  |  | Drednaw in the Fields of Honor |
| fijo | Comfey | 15 | Prado Reverencia |  |  |  | Comfey in the Fields of Honor |
| fijo | Rockruff | 15 | Prado Reverencia |  |  |  | Rockruff in the Fields of Honor |
| fijo | Starmie | 20 | Prado Reverencia |  |  |  | Starmie in the Fields of Honor |
| fijo | Lopunny | 22 | Prado Reverencia |  |  |  | Lopunny in the Fields of Honor |
| fijo | Malamar | 26 | Prado Reverencia |  |  |  | Malamar in the Fields of Honor, Soothing Wetlands |
| fijo | Luxio | 20 | Prado Reverencia |  |  |  | Luxio in the Fields of Honor, Soothing Wetlands |
| fijo | Zorua | 15 | Prado Reverencia |  |  |  | Zorua in the Fields of Honor, Soothing Wetlands |
| fijo | Wigglytuff | 27 | Prado Reverencia |  |  |  | Wigglytuff in the Fields of Honor, Soothing Wetlands |
| fijo | Marill | 15 | Prado Reverencia |  |  |  | Marill in the Fields of Honor, Soothing Wetlands |
| fijo | Fletchinder | 20 | Prado Reverencia |  |  |  | Fletchinder in the Fields of Honor, in the Soothing Wetlands |
| fijo | Kadabra | 20 | Prado Reverencia |  |  |  | Kadabra in the Fields of Honor, in the Soothing Wetlands |
| fijo | Pikachu | 15 | Prado Reverencia |  |  |  | Pikachu in the Fields of Honor, in the Soothing Wetlands |
| fijo | Drednaw | 20 | Humedal Frescor |  |  |  | Drednaw in the Soothing Wetlands |
| fijo | Comfey | 15 | Humedal Frescor |  |  |  | Comfey in the Soothing Wetlands |
| fijo | Rockruff | 15 | Humedal Frescor |  |  |  | Rockruff in the Soothing Wetlands |
| fijo | Quagsire | 20 | Humedal Frescor |  |  |  | Quagsire in the Soothing Wetlands |
| fijo | Bouffalant | 20 | Humedal Frescor |  |  |  | Bouffalant in the Soothing Wetlands |
| fijo | Blissey | 22 | Humedal Frescor |  |  |  | Blissey in the Soothing Wetlands |
| fijo | Drapion | 22 | Humedal Frescor |  |  |  | Drapion in the Soothing Wetlands |
| fijo | Lickilicky | 27 | Humedal Frescor |  |  |  | Lickilicky in the Soothing Wetlands |
| fijo | Luxray | 32 | Humedal Frescor |  |  |  | Luxray in the Soothing Wetlands |
| fijo | Lopunny | 22 | Humedal Frescor |  |  |  | Lopunny in the Soothing Wetlands |
| fijo | Politoed | 32 | Humedal Frescor |  |  |  | Politoed in the Soothing Wetlands |
| fijo | Poliwhirl | 20 | Humedal Frescor |  |  |  | Poliwhirl in the Soothing Wetlands |
| fijo | Lilligant | 22 | Humedal Frescor |  |  |  | Lilligant in the Soothing Wetlands |
| fijo | Talonflame | 32 | Humedal Frescor |  |  |  | Talonflame in the Soothing Wetlands |
| fijo | Raichu | 26 | Humedal Frescor |  |  |  | Raichu in the Soothing Wetlands, in the Forest of Focus |
| fijo | Azumarill | 21 | Humedal Frescor |  |  |  | Azumarill in the Soothing Wetlands, in the Forest of Focus |
| fijo | Emolga | 20 | Humedal Frescor |  |  |  | Emolga in the Soothing Wetlands (c), Forest of Focus |
| fijo | Barraskewda | 42 | Humedal Frescor |  |  |  | Barraskewda in the Soothing Wetlands, Challenge Beach |
| fijo | Drednaw | 21 |  |  |  |  | new()     { Species = 834, Level = 21, Location = -1 }, // Drednaw |
| fijo | Golisopod | 26 |  |  |  |  | new()     { Species = 768, Level = 26, Location = -1 }, // Golisopod |
| fijo | Pikachu | 22 | Bosque Concentración |  |  |  | Pikachu in the Forest of Focus |
| fijo | Crawdaunt | 26 | Bosque Concentración |  |  |  | Crawdaunt in the Forest of Focus |
| fijo | Wigglytuff | 26 | Bosque Concentración |  |  |  | Wigglytuff in the Forest of Focus |
| fijo | Sandslash | 26 | Bosque Concentración |  |  |  | Sandslash in the Forest of Focus |
| fijo | Escavalier | 32 | Bosque Concentración |  |  |  | Escavalier in the Forest of Focus |
| fijo | Cubone | 20 | Bosque Concentración |  |  |  | Cubone in the Forest of Focus |
| fijo | Scolipede | 32 | Bosque Concentración |  |  |  | Scolipede in the Forest of Focus |
| fijo | Larvesta | 15 | Bosque Concentración |  |  |  | Larvesta in the Forest of Focus |
| fijo | Tangrowth | 36 | Bosque Concentración |  |  |  | Tangrowth in the Forest of Focus |
| fijo | Pichu | 20 | Bosque Concentración |  |  |  | Pichu in the Forest of Focus |
| fijo | Cramorant | 20 | Bosque Concentración |  |  |  | Cramorant in the Forest of Focus |
| fijo | Accelgor | 32 | Bosque Concentración |  |  |  | Accelgor in the Forest of Focus |
| fijo | Golduck | 26 | Bosque Concentración |  |  |  | Golduck in the Forest of Focus |
| fijo | Amoonguss | 26 | Bosque Concentración |  |  |  | Amoonguss in the Forest of Focus |
| fijo | Comfey | 22 | Bosque Concentración |  |  |  | Comfey in the Forest of Focus |
| fijo | Zorua | 22 | Bosque Concentración |  |  |  | Zorua in the Forest of Focus |
| fijo | Jigglypuff | 20 | Bosque Concentración |  |  |  | Jigglypuff in the Forest of Focus |
| fijo | Barraskewda | 42 | Bosque Concentración |  |  |  | Barraskewda in the Forest of Focus |
| fijo | Whiscash | 42 | Bosque Concentración |  |  |  | Whiscash in the Forest of Focus |
| fijo | Lurantis | 27 | Bosque Concentración |  |  |  | Lurantis in the Forest of Focus, on Challenge Beach |
| fijo | Gardevoir | 36 | Bosque Concentración |  |  |  | Gardevoir in the Forest of Focus, Training Lowlands |
| fijo | Gallade | 20 |  |  |  |  | new()     { Species = 475, Level = 20, Location = -1 }, // Gallade |
| fijo | Bisharp | 20 |  |  |  |  | new()     { Species = 625, Level = 20, Location = -1 }, // Bisharp |
| fijo | Magneton | 27 |  |  |  |  | new()     { Species = 082, Level = 27, Location = -1 }, // Magneton |
| fijo | Marowak | 20 |  |  |  |  | new()     { Species = 105, Level = 20, Location = -1 }, // Marowak |
| fijo | Marill | 15 | Playa Desafío |  |  |  | Marill on Challenge Beach |
| fijo | Magnezone | 36 | Playa Desafío |  |  |  | Magnezone on Challenge Beach |
| fijo | Raichu | 29 | Playa Desafío |  |  |  | Raichu on Challenge Beach |
| fijo | Volcarona | 42 | Playa Desafío |  |  |  | Volcarona on Challenge Beach |
| fijo | Malamar | 29 | Playa Desafío |  |  |  | Malamar on Challenge Beach |
| fijo | Lopunny | 27 | Playa Desafío |  |  |  | Lopunny on Challenge Beach |
| fijo | Drapion | 27 | Playa Desafío |  |  |  | Drapion on Challenge Beach |
| fijo | Crustle | 20 |  |  |  |  | new()     { Species = 558, Level = 20, Location = -1 }, // Crustle |
| fijo | Comfey | 25 | Playa Desafío |  |  |  | Comfey on Challenge Beach |
| fijo | Morpeko | 25 | Playa Desafío |  |  |  | Morpeko on Challenge Beach |
| fijo | Drednaw | 26 | Playa Desafío |  |  |  | Drednaw on Challenge Beach |
| fijo | Wigglytuff | 29 | Playa Desafío |  |  |  | Wigglytuff on Challenge Beach |
| fijo | Swoobat | 27 | Playa Desafío |  |  |  | Swoobat on Challenge Beach |
| fijo | Pelipper | 26 | Playa Desafío |  |  |  | Pelipper on Challenge Beach |
| fijo | Magneton | 26 | Playa Desafío |  |  |  | Magneton on Challenge Beach |
| fijo | Drifblim | 26 | Playa Desafío |  |  |  | Drifblim on Challenge Beach |
| fijo | Golisopod | 36 | Playa Desafío |  |  |  | Golisopod on Challenge Beach |
| fijo | Fletchinder | 26 | Playa Desafío |  |  |  | Fletchinder on Challenge Beach |
| fijo | Crawdaunt | 27 | Playa Desafío |  |  |  | Crawdaunt on Challenge Beach |
| fijo | Azumarill | 27 | Playa Desafío |  |  |  | Azumarill on Challenge Beach |
| fijo | Lilligant | 26 | Playa Desafío |  |  |  | Lilligant on Challenge Beach |
| fijo | Cramorant | 24 | Playa Desafío |  |  |  | Cramorant on Challenge Beach |
| fijo | Golduck | 27 | Playa Desafío |  |  |  | Golduck on Challenge Beach |
| fijo | Dedenne | 25 | Playa Desafío |  |  |  | Dedenne on Challenge Beach |
| fijo | Chansey | 27 |  |  |  |  | new()     { Species = 113, Level = 27, Location = -1 }, // Chansey |
| fijo | Luxray | 36 | Playa Desafío |  |  |  | Luxray on Challenge Beach |
| fijo | Kingler | 26 | Playa Desafío |  |  |  | Kingler on Challenge Beach |
| fijo | Starmie | 26 | Playa Desafío |  |  |  | Starmie on Challenge Beach |
| fijo | Toxapex | 26 | Playa Desafío |  |  |  | Toxapex on Challenge Beach |
| fijo | Octillery | 45 | Playa Desafío |  |  |  | Octillery on Challenge Beach |
| fijo | Lanturn | 42 | Playa Desafío |  |  |  | Lanturn on Challenge Beach |
| fijo | Jellicent | 42 | Playa Desafío |  |  |  | Jellicent on Challenge Beach |
| fijo | Crawdaunt | 42 | Playa Desafío |  |  |  | Crawdaunt on Challenge Beach, Training Lowlands |
| fijo | Cloyster | 42 | Playa Desafío |  |  |  | Cloyster on Challenge Beach |
| fijo | Gyarados | 50 | Playa Desafío |  |  |  | Gyarados on Challenge Beach |
| fijo | Gyarados | 50 | Bahía Circular |  |  |  | Gyarados in Loop Lagoon |
| fijo | Poliwrath | 36 | Cueva Contienda |  |  |  | Poliwrath in Brawlers' Cave |
| fijo | Loudred | 26 | Cueva Contienda |  |  |  | Loudred in Brawlers' Cave |
| fijo | Swoobat | 26 | Cueva Contienda |  |  |  | Swoobat in Brawlers' Cave |
| fijo | Druddigon | 36 | Cueva Contienda |  |  |  | Druddigon in Brawlers' Cave |
| fijo | Golduck | 26 | Cueva Contienda |  |  |  | Golduck in Brawlers' Cave |
| fijo | Gigalith | 42 | Cueva Contienda |  |  |  | Gigalith in Brawlers' Cave |
| fijo | Crustle | 26 | Cueva Contienda |  |  |  | Crustle on Challenge Road, Brawlers' Cave (c), Training Lowlands |
| fijo | Whiscash | 42 | Cueva Contienda |  |  |  | Whiscash in Courageous Cavern, Brawlers' Cave |
| fijo | Mienshao | 28 | Ruta Desafío |  |  |  | Mienshao on Challenge Road |
| fijo | Bisharp | 36 | Ruta Desafío |  |  |  | Bisharp on Challenge Road |
| fijo | Salazzle | 28 | Ruta Desafío |  |  |  | Salazzle on Challenge Road |
| fijo | Gallade | 32 | Ruta Desafío |  |  |  | Gallade on Challenge Road |
| fijo | Lycanroc | 32 | Ruta Desafío |  |  |  | Lycanroc on Challenge Road |
| fijo | Lycanroc (forma 1) | 32 | Ruta Desafío |  |  |  | Lycanroc-1 on Challenge Road |
| fijo | Scizor | 40 | Ruta Desafío |  |  |  | Scizor on Challenge Road |
| fijo | Drifblim | 26 | Ruta Desafío |  |  |  | Drifblim on Challenge Road |
| fijo | Magneton | 26 | Ruta Desafío |  |  |  | Magneton on Challenge Road |
| fijo | Herdier | 28 | Ruta Desafío |  |  |  | Herdier on Challenge Road, Training Lowlands |
| fijo | Crustle | 28 | Cueva Tenacidad |  |  |  | Crustle in Courageous Cavern |
| fijo | Golisopod | 32 | Cueva Tenacidad |  |  |  | Golisopod in Courageous Cavern |
| fijo | Swoobat | 28 | Cueva Tenacidad |  |  |  | Swoobat in Courageous Cavern |
| fijo | Drednaw | 28 | Cueva Tenacidad |  |  |  | Drednaw in Courageous Cavern |
| fijo | Druddigon | 42 | Cueva Tenacidad |  |  |  | Druddigon in Courageous Cavern |
| fijo | Barraskewda | 42 | Cueva Tenacidad |  |  |  | Barraskewda in the Courageous Cavern |
| fijo | Tentacruel | 42 | Cueva Tenacidad |  |  |  | Tentacruel in Courageous Cavern |
| fijo | Gigalith | 42 |  |  |  |  | new()     { Species = 526, Level = 42, Location = -1 }, // Gigalith |
| fijo | Chansey | 30 |  |  |  |  | new()     { Species = 113, Level = 30, Location = -1 }, // Chansey |
| fijo | Golisopod | 32 |  |  |  |  | new()     { Species = 768, Level = 32, Location = -1 }, // Golisopod |
| fijo | Crustle | 30 |  |  |  |  | new()     { Species = 558, Level = 30, Location = -1 }, // Crustle |
| fijo | Jellicent | 42 | Bahía Circular |  |  |  | Jellicent in Loop Lagoon |
| fijo | Malamar | 32 | Bahía Circular |  |  |  | Malamar in Loop Lagoon |
| fijo | Wigglytuff | 32 | Bahía Circular |  |  |  | Wigglytuff in Loop Lagoon |
| fijo | Luxio | 30 | Bahía Circular |  |  |  | Luxio in Loop Lagoon |
| fijo | Drednaw | 30 | Bahía Circular |  |  |  | Drednaw in Loop Lagoon |
| fijo | Pincurchin | 22 | Bahía Circular |  |  |  | Pincurchin in Loop Lagoon |
| fijo | Toxapex | 26 | Bahía Circular |  |  |  | Toxapex in Loop Lagoon |
| fijo | Grapploct | 32 | Bahía Circular |  |  |  | Grapploct in Loop Lagoon |
| fijo | Palossand | 32 | Bahía Circular |  |  |  | Palossand in Loop Lagoon |
| fijo | Alakazam | 50 | Bahía Circular |  |  |  | Alakazam in Loop Lagoon |
| fijo | Zoroark | 50 | Bahía Circular |  |  |  | Zoroark in Loop Lagoon |
| fijo | Magnezone | 50 | Bahía Circular |  |  |  | Magnezone in Loop Lagoon |
| fijo | Rockruff | 40 | Bahía Circular |  |  |  | Rockruff in Loop Lagoon |
| fijo | Larvesta | 40 | Bahía Circular |  |  |  | Larvesta in Loop Lagoon |
| fijo | Pelipper | 42 | Bahía Circular |  |  |  | Pelipper in Loop Lagoon |
| fijo | Luxray | 50 | Bahía Circular |  |  |  | Luxray in Loop Lagoon |
| fijo | Talonflame | 50 | Bahía Circular |  |  |  | Talonflame in Loop Lagoon |
| fijo | Stoutland | 42 | Llano Entrenamiento |  |  |  | Stoutland in the Training Lowlands |
| fijo | Bisharp | 36 | Llano Entrenamiento |  |  |  | Bisharp in the Training Lowlands |
| fijo | Luxray | 36 | Llano Entrenamiento |  |  |  | Luxray in the Training Lowlands |
| fijo | Talonflame | 36 | Llano Entrenamiento |  |  |  | Talonflame in the Training Lowlands |
| fijo | Wigglytuff | 30 | Llano Entrenamiento |  |  |  | Wigglytuff in the Training Lowlands |
| fijo | Kingler | 28 | Llano Entrenamiento |  |  |  | Kingler in the Training Lowlands |
| fijo | Kangaskhan | 32 | Llano Entrenamiento |  |  |  | Kangaskhan in the Training Lowlands |
| fijo | Scyther | 28 | Llano Entrenamiento |  |  |  | Scyther in the Training Lowlands |
| fijo | Luxio | 28 | Llano Entrenamiento |  |  |  | Luxio in the Training Lowlands |
| fijo | Comfey | 28 | Llano Entrenamiento |  |  |  | Comfey in the Training Lowlands |
| fijo | Drapion | 28 | Llano Entrenamiento |  |  |  | Drapion in the Training Lowlands |
| fijo | Pelipper | 28 | Llano Entrenamiento |  |  |  | Pelipper in the Training Lowlands |
| fijo | Skarmory | 26 | Ruta Desafío |  |  |  | Skarmory on Challenge Road |
| fijo | Swoobat | 28 | Llano Entrenamiento |  |  |  | Swoobat in the Training Lowlands |
| fijo | Miltank | 28 | Llano Entrenamiento |  |  |  | Miltank in the Training Lowlands |
| fijo | Magneton | 28 | Llano Entrenamiento |  |  |  | Magneton in the Training Lowlands |
| fijo | Fletchinder | 28 | Llano Entrenamiento |  |  |  | Fletchinder in the Training Lowlands |
| fijo | Skarmory | 26 | Llano Entrenamiento |  |  |  | Skarmory in the Training Lowlands |
| fijo | Tauros | 28 | Llano Entrenamiento |  |  |  | Tauros in the Training Lowlands |
| fijo | Malamar | 28 | Llano Entrenamiento |  |  |  | Malamar in the Training Lowlands |
| fijo | Lilligant | 28 | Llano Entrenamiento |  |  |  | Lilligant in the Training Lowlands |
| fijo | Drifblim | 28 | Llano Entrenamiento |  |  |  | Drifblim in the Training Lowlands |
| fijo | Golduck | 26 | Llano Entrenamiento |  |  |  | Golduck in the Training Lowlands |
| fijo | Azumarill | 26 | Llano Entrenamiento |  |  |  | Azumarill in the Training Lowlands |
| fijo | Accelgor | 36 | Llano Entrenamiento |  |  |  | Accelgor in the Training Lowlands |
| fijo | Scizor | 42 | Llano Entrenamiento |  |  |  | Scizor in the Training Lowlands |
| fijo | Escavalier | 36 | Llano Entrenamiento |  |  |  | Escavalier in the Training Lowlands |
| fijo | Shelmet | 26 | Llano Entrenamiento |  |  |  | Shelmet in the Training Lowlands |
| fijo | Karrablast | 26 | Llano Entrenamiento |  |  |  | Karrablast in the Training Lowlands |
| fijo | Barraskewda | 42 | Llano Entrenamiento |  |  |  | Barraskewda in the Training Lowlands |
| fijo | Krookodile | 50 | Cuenca Arenosa |  |  |  | Krookodile in the Potbottom Desert |
| fijo | Rhyperior | 50 | Cuenca Arenosa |  |  |  | Rhyperior in the Potbottom Desert |
| fijo | Marowak | 42 | Cuenca Arenosa |  |  |  | Marowak in the Potbottom Desert |
| fijo | Krokorok | 42 | Cuenca Arenosa |  |  |  | Krokorok in the Potbottom Desert |
| fijo | Rhydon | 42 | Cuenca Arenosa |  |  |  | Rhydon in the Potbottom Desert |
| fijo | Torkoal | 42 | Cuenca Arenosa |  |  |  | Torkoal in the Potbottom Desert |
| fijo | Sandaconda | 42 | Cuenca Arenosa |  |  |  | Sandaconda in the Potbottom Desert |
| fijo | Volcarona | 50 | Cuenca Arenosa |  |  |  | Volcarona in the Potbottom Desert |
| fijo | Sandslash | 42 | Cuenca Arenosa |  |  |  | Sandslash in the Potbottom Desert |
| fijo | Rotom | 50 | Mar Gimnástico |  |  |  | Rotom in the Workout Sea |
| fijo | Rotom (forma 1) | 50 | Mar Gimnástico |  |  |  | Rotom-1 in the Workout Sea |
| fijo | Rotom (forma 2) | 50 | Mar Gimnástico |  |  |  | Rotom-2 in the Workout Sea |
| fijo | Rotom (forma 3) | 50 | Mar Gimnástico |  |  |  | Rotom-3 in the Workout Sea |
| fijo | Rotom (forma 4) | 50 | Mar Gimnástico |  |  |  | Rotom-4 in the Workout Sea |
| fijo | Rotom (forma 5) | 50 | Mar Gimnástico |  |  |  | Rotom-5 in the Workout Sea |
| fijo | Ditto | 50 | Mar Gimnástico |  |  |  | Ditto in the Workout Sea |
| fijo | Blissey | 50 |  |  |  |  | new()     { Species = 242, Level = 50, Location = -1 }, // Blissey |
| fijo | Exeggutor | 50 | Mar Gimnástico |  |  |  | Exeggutor in the Workout Sea |
| fijo | Exeggutor | 50 | Mar Islejos |  |  |  | Exeggutor in the Insular Sea |
| fijo | Zoroark | 50 | Mar Islejos |  |  |  | Zoroark in the Insular Sea |
| fijo | Magnezone | 50 | Mar Islejos |  |  |  | Magnezone in the Insular Sea |
| fijo | Volcarona | 50 | Mar Islejos |  |  |  | Volcarona in the Insular Sea |
| fijo | Pelipper | 45 | Mar Islejos |  |  |  | Pelipper in the Insular Sea |
| fijo | Alakazam | 50 | Mar Islejos |  |  |  | Alakazam in the Insular Sea |
| fijo | Comfey | 50 | Mar Islejos |  |  |  | Comfey in the Insular Sea, Honeycalm Sea |
| fijo | Kingdra | 60 | Mar Meloso |  |  |  | Kingdra in the Honeycalm Sea |
| fijo | Seadra | 45 | Mar Meloso |  |  |  | Seadra in the Honeycalm Sea |
| fijo | Lilligant | 45 | Isla Melosa |  |  |  | Lilligant on Honeycalm Island |
| fijo | Combee | 40 | Isla Melosa |  |  |  | Combee on Honeycalm Island |
| fijo | Articuno (forma 1) | 70 | Campo Bajocero | Mirada Heladora, Vendaval, Psicocorte, Psicocambio |  |  | Articuno-1 in the Crown Tundra |
| fijo | Zapdos (forma 1) | 70 | Pradera Radiante | Patada Relámpago, Pico Taladro, Inversión, Foco Energía |  |  | Zapdos-1 in a Wild Area |
| fijo | Moltres (forma 1) | 70 | Prado Reverencia | Furia Candente, Vendaval, Golpe Bajo, Maquinación |  |  | Moltres-1 on the Isle of Armor |
| fijo | Regirock | 70 | Ruinas Pico Roca | Fuerza Bruta, Roca Afilada, Machada, Maldición |  |  | Regirock |
| fijo | Regice | 70 | Ruinas Iceberg | Rayo Hielo, Electrocañón, Amnesia, Viento Hielo |  |  | Regice |
| fijo | Registeel | 70 | Ruinas Hierro | Cuerpo Pesado, Cañón Resplandor, Defensa Férrea, Rayo Carga |  |  | Registeel |
| fijo | Regieleki | 70 | Ruinas del Dilema | Electrojaula, Electrotela, Veloc. Extrema, Levitón |  |  | Regieleki |
| fijo | Regidrago | 70 | Ruinas del Dilema | Dracoenergía, Garra Dragón, Machada, Aguzar |  |  | Regidrago |
| fijo | Regigigas | 10 | Lecho del Gigante | Gigaimpacto, Cabezazo Zen, Machada, Agarrón |  |  | Regigigas in the Giant's Bed |
| fijo | Cobalion | 70 | Mar Gélido |  |  |  | Cobalion at the Frigid Sea |
| fijo | Terrakion | 70 | Gruta del Lago |  |  |  | Terrakion in Lakeside Cavern |
| fijo | Virizion | 70 | Lecho del Gigante |  |  |  | Virizion at Giant's Bed |
| fijo | Keldeo (forma 1) | 65 | Lago Bolaguna | Sable Místico, Espada Santa, Danza Espada, Hidrobomba |  |  | Keldeo-1 at Ballimere Lake |
| fijo | Glastrier | 75 |  |  |  |  | new()     { Species = 896, Level = 75, Location = -1, Moves = new(556,037,419,023}, FlawlessIVCount = 3, Shiny = Never, Ability = OnlyFirst }, // Glastrier |
| fijo | Spectrier | 75 |  |  |  |  | new()     { Species = 897, Level = 75, Location = -1, Moves = new(247,037,506,024}, FlawlessIVCount = 3, Shiny = Never, Ability = OnlyFirst }, // Spectrier |
| fijo | Calyrex | 80 | Templo Corona | Gigadrenado, Psíquico, Psicocarga, Pulso Cura |  |  | Calyrex |
| fijo | Spiritomb | 72 | Lago Bolaguna |  |  |  | Spiritomb at Ballimere Lake |
| fijo | Poipole | 60 |  |  |  |  | new()     { Species = 803, Level = 60, Location = -1, FlawlessIVCount = 3, Shiny = Never, Ability = OnlyFirst }, // Poipole |
| fijo | Cosmog | 60 |  |  |  |  | new()     { Species = 789, Level = 60, Location = -1, FlawlessIVCount = 3, Shiny = Never, Ability = OnlyFirst }, // Cosmog |
| fijo | Victini | 70 |  |  |  |  | new()     { Species = 494, Level = 70, Location = -1, FlawlessIVCount = 3, Shiny = Never, Ability = OnlyFirst }, // Victini |
| fijo | Mamoswine | 65 | Campo Deslizante |  |  |  | Mamoswine on Slippery Slope |
| fijo | Abomasnow | 65 | Campo Deslizante |  |  |  | Abomasnow on Slippery Slope |
| fijo | Amaura | 60 | Campo Deslizante |  |  |  | Amaura on Slippery Slope |
| fijo | Swablu | 60 | Campo Deslizante |  |  |  | Swablu on Slippery Slope |
| fijo | Jynx | 62 | Campo Deslizante |  |  |  | Jynx on Slippery Slope |
| fijo | Hattrem | 62 | Campo Deslizante |  |  |  | Hattrem on Slippery Slope |
| fijo | Froslass | 63 | Campo Deslizante |  |  |  | Froslass on Slippery Slope |
| fijo | Glalie | 63 | Campo Deslizante |  |  |  | Glalie on Slippery Slope |
| fijo | Magmortar | 65 | Campo Deslizante |  |  |  | Magmortar on Slippery Slope |
| fijo | Snorlax | 65 | Campo Deslizante |  |  |  | Snorlax on Slippery Slope |
| fijo | Snom | 60 | Campo Deslizante |  |  |  | Snom on Slippery Slope |
| fijo | Dubwool | 63 | Campo Deslizante |  |  |  | Dubwool on Slippery Slope, Frostpoint Field |
| fijo | Weavile | 63 | Campo Deslizante |  |  |  | Weavile on Slippery Slope, Frostpoint Field |
| fijo | Audino | 62 | Campo Deslizante |  |  |  | Audino on Slippery Slope, Frostpoint Field |
| fijo | Cryogonal | 62 | Campo Deslizante |  |  |  | Cryogonal on Slippery Slope, Frostpoint Field, Giant's Bed |
| fijo | Mimikyu | 62 | Campo Deslizante |  |  |  | Mimikyu on Slippery Slope, Frostpoint Field, Giant's Bed, Old Cemetery |
| fijo | Magmar | 62 | Campo Deslizante |  |  |  | Magmar on Slippery Slope, Giant's Bed |
| fijo | Grimmsnarl | 65 | Campo Deslizante |  |  |  | Grimmsnarl on Slippery Slope, Giant's Bed |
| fijo | Trevenant | 63 | Campo Deslizante |  |  |  | Trevenant on Slippery Slope, Giant's Bed, Old Cemetery |
| fijo | Jynx | 62 | Campo Bajocero |  |  |  | Jynx in Frostpoint Field |
| fijo | Abomasnow | 65 | Campo Bajocero |  |  |  | Abomasnow in Frostpoint Field |
| fijo | Amaura | 60 | Campo Bajocero |  |  |  | Amaura in Frostpoint Field |
| fijo | Eevee | 60 | Campo Bajocero |  |  |  | Eevee in Frostpoint Field |
| fijo | Nidoran♀ | 60 | Campo Bajocero |  |  |  | Nidoran♀ in Frostpoint Field |
| fijo | Nidoran♂ | 60 | Campo Bajocero |  |  |  | Nidoran♂ in Frostpoint Field |
| fijo | Absol | 62 | Campo Bajocero |  |  |  | Absol in Frostpoint Field |
| fijo | Snorlax | 65 | Campo Bajocero |  |  |  | Snorlax in Frostpoint Field |
| fijo | Vanilluxe | 65 | Campo Bajocero |  |  |  | Vanilluxe in Frostpoint Field, Giant's Bed |
| fijo | Swablu | 60 | Campo Bajocero |  |  |  | Swablu in Frostpoint Field, Giant's Bed |
| fijo | Nidoking | 65 | Campo Bajocero |  |  |  | Nidoking in Frostpoint Field, Giant's Bed |
| fijo | Nidorina | 63 | Campo Bajocero |  |  |  | Nidorina in Frostpoint Field (c), in the Giant's Bed |
| fijo | Hatterene | 65 | Campo Bajocero |  |  |  | Hatterene in Frostpoint Field, Giant's Bed |
| fijo | Bronzong | 65 | Campo Bajocero |  |  |  | Bronzong in Frostpoint Field (c), Giant's Foot |
| fijo | Nidoran♀ | 60 | Lecho del Gigante |  |  |  | Nidoran♀ in the Giant's Bed |
| fijo | Dubwool | 63 | Lecho del Gigante |  |  |  | Dubwool in the Giant's Bed |
| fijo | Aerodactyl | 65 | Lecho del Gigante |  |  |  | Aerodactyl in the Giant's Bed |
| fijo | Eevee | 60 | Lecho del Gigante |  |  |  | Eevee in the Giant's Bed |
| fijo | Leafeon | 63 | Lecho del Gigante |  |  |  | Leafeon in the Giant's Bed |
| fijo | Nidorino | 63 | Lecho del Gigante |  |  |  | Nidorino in the Giant's Bed |
| fijo | Conkeldurr | 65 | Lecho del Gigante |  |  |  | Conkeldurr in the Giant's Bed |
| fijo | Greedent | 65 | Lecho del Gigante |  |  |  | Greedent in the Giant's Bed |
| fijo | Nidoqueen | 65 | Lecho del Gigante |  |  |  | Nidoqueen in the Giant's Bed |
| fijo | Obstagoon | 65 | Lecho del Gigante |  |  |  | Obstagoon in the Giant's Bed |
| fijo | Chandelure | 65 | Lecho del Gigante |  |  |  | Chandelure in the Giant's Bed |
| fijo | Araquanid | 65 | Lecho del Gigante |  |  |  | Araquanid in the Giant's Bed |
| fijo | Vaporeon | 63 | Lecho del Gigante |  |  |  | Vaporeon in the Giant's Bed |
| fijo | Galvantula | 63 | Lecho del Gigante |  |  |  | Galvantula in the Giant's Bed |
| fijo | Electivire | 65 | Lecho del Gigante |  |  |  | Electivire in the Giant's Bed |
| fijo | Jolteon | 63 | Lecho del Gigante |  |  |  | Jolteon in the Giant's Bed |
| fijo | Electabuzz | 63 | Lecho del Gigante |  |  |  | Electabuzz in the Giant's Bed |
| fijo | Magmortar | 63 | Lecho del Gigante |  |  |  | Magmortar in the Giant's Bed |
| fijo | Heatmor | 63 | Lecho del Gigante |  |  |  | Heatmor in the Giant's Bed |
| fijo | Durant | 63 | Lecho del Gigante |  |  |  | Durant in the Giant's Bed |
| fijo | Flareon | 63 | Lecho del Gigante |  |  |  | Flareon in the Giant's Bed |
| fijo | Umbreon | 63 | Lecho del Gigante |  |  |  | Umbreon in the Giant's Bed |
| fijo | Espeon | 63 | Lecho del Gigante |  |  |  | Espeon in the Giant's Bed |
| fijo | Absol | 65 | Lecho del Gigante |  |  |  | Absol in the Giant's Bed |
| fijo | Glaceon | 63 | Lecho del Gigante |  |  |  | Glaceon in the Giant's Bed |
| fijo | Sylveon | 63 | Lecho del Gigante |  |  |  | Sylveon in the Giant's Bed |
| fijo | Clefable | 63 | Lecho del Gigante |  |  |  | Clefable in the Giant's Bed |
| fijo | Whiscash | 65 | Lecho del Gigante |  |  |  | Whiscash in the Giant's Bed |
| fijo | Polteageist | 63 | Lecho del Gigante |  |  |  | Polteageist in the Giant's Bed, Old Cemetery |
| fijo | Dragapult | 65 | Lecho del Gigante |  |  |  | Dragapult in the Giant's Bed, Old Cemetery |
| fijo | Froslass | 65 | Lecho del Gigante |  |  |  | Froslass in the Giant's Bed, Old Cemetery, Snowslide Slope |
| fijo | Bronzong | 63 | Lecho del Gigante |  |  |  | Bronzong in the Giant's Bed, Snowslide Slope (c) |
| fijo | Glalie | 65 | Lecho del Gigante |  |  |  | Glalie in the Giant's Bed, Snowslide Slope |
| fijo | Altaria | 65 | Lecho del Gigante |  |  |  | Altaria in the Giant's Bed, Path to the Peak, Giant's Foot, Frigid Sea, Ballimere Lake |
| fijo | Claydol | 65 | Lecho del Gigante |  |  |  | Claydol in the Giant's Bed, Giant's Foot |
| fijo | Audino | 62 | Lecho del Gigante |  |  |  | Audino in the Giant's Bed, Giant's Foot |
| fijo | Gyarados | 67 | Lecho del Gigante |  |  |  | Gyarados in the Giant's Bed, Ballimere Lake |
| fijo | Milotic | 67 | Lecho del Gigante |  |  |  | Milotic in the Giant's Bed, Ballimere Lake |
| fijo | Snom | 62 | Desfiladero Nevado |  |  |  | Snom on Snowslide Slope |
| fijo | Amaura | 62 | Desfiladero Nevado |  |  |  | Amaura on Snowslide Slope |
| fijo | Druddigon | 65 | Desfiladero Nevado |  |  |  | Druddigon on Snowslide Slope |
| fijo | Dubwool | 65 | Desfiladero Nevado |  |  |  | Dubwool on Snowslide Slope |
| fijo | Aurorus | 65 | Desfiladero Nevado |  |  |  | Aurorus on Snowslide Slope |
| fijo | Metagross | 68 | Desfiladero Nevado |  |  |  | Metagross on Snowslide Slope |
| fijo | Weavile | 65 | Desfiladero Nevado |  |  |  | Weavile on Snowslide Slope |
| fijo | Trevenant | 65 | Desfiladero Nevado |  |  |  | Trevenant on Snowslide Slope |
| fijo | Magmortar | 67 | Desfiladero Nevado |  |  |  | Magmortar on Snowslide Slope |
| fijo | Glalie | 67 | Desfiladero Nevado |  |  |  | Glalie on Snowslide Slope |
| fijo | Metang | 63 | Desfiladero Nevado |  |  |  | Metang on Snowslide Slope, Tunnel to the Top (c) |
| fijo | Cryogonal | 65 | Desfiladero Nevado |  |  |  | Cryogonal on Snowslide Slope, Giant's Foot |
| fijo | Beartic | 67 | Desfiladero Nevado |  |  |  | Beartic on Snowslide Slope, Frigid Sea, Three-Point Pass |
| fijo | Magmar | 65 | Desfiladero Nevado |  |  |  | Magmar on Snowslide Slope, Ballimere Lake |
| fijo | Vanilluxe | 67 | Desfiladero Nevado |  |  |  | Vanilluxe on Snowslide Slope |
| fijo | Grimmsnarl | 67 | Desfiladero Nevado |  |  |  | Grimmsnarl on Snowslide Slope |
| fijo | Absol | 67 | Desfiladero Nevado |  |  |  | Absol on Snowslide Slope, Path to the Peak, Giant's Foot |
| fijo | Mimikyu | 65 | Desfiladero Nevado |  |  |  | Mimikyu on Snowslide Slope, Giant's Foot, Ballimere Lake |
| fijo | Clefable | 65 | Desfiladero Nevado |  |  |  | Clefable on Snowslide Slope |
| fijo | Clefable | 65 | Túnel Ascensión |  |  |  | Clefable in the Tunnel to the Top |
| fijo | Druddigon | 65 | Túnel Ascensión |  |  |  | Druddigon in the Tunnel to the Top |
| fijo | Froslass | 65 | Túnel Ascensión |  |  |  | Froslass in the Tunnel to the Top |
| fijo | Carbink | 65 | Túnel Ascensión |  |  |  | Carbink in the Tunnel to the Top |
| fijo | Zubat | 63 | Túnel Ascensión |  |  |  | Zubat in the Tunnel to the Top, Roaring-Sea Caves |
| fijo | Golbat | 65 | Túnel Ascensión |  |  |  | Golbat in the Tunnel to the Top |
| fijo | Frosmoth | 65 | Senda Blancacima |  |  |  | Frosmoth on the Path to the Peak |
| fijo | Druddigon | 65 | Senda Blancacima |  |  |  | Druddigon on the Path to the Peak |
| fijo | Centiskorch | 67 | Suela del Gigante |  |  |  | Centiskorch at the Giant's Foot |
| fijo | Copperajah | 67 | Suela del Gigante |  |  |  | Copperajah at the Giant's Foot |
| fijo | Conkeldurr | 67 | Suela del Gigante |  |  |  | Conkeldurr at the Giant's Foot |
| fijo | Archen | 63 | Suela del Gigante |  |  |  | Archen at the Giant's Foot |
| fijo | Magmar | 65 | Suela del Gigante |  |  |  | Magmar at the Giant's Foot |
| fijo | Araquanid | 67 | Suela del Gigante |  |  |  | Araquanid at Ballimere Lake, Giant's Foot |
| fijo | Electabuzz | 65 | Suela del Gigante |  |  |  | Electabuzz at the Giant's Foot, Ballimere Lake |
| fijo | Archeops | 67 |  |  |  |  | new()     { Species = 567, Level = 67, Location = -1 }, // Archeops |
| fijo | Lucario | 67 | Grutas Sonamar |  |  |  | Lucario in Roaring-Sea Caves |
| fijo | Golbat | 65 | Grutas Sonamar |  |  |  | Golbat in the Roaring-Sea Caves |
| fijo | Spheal | 63 | Mar Gélido |  |  |  | Spheal at the Frigid Sea |
| fijo | Sealeo | 65 | Mar Gélido |  |  |  | Sealeo at the Frigid Sea |
| fijo | Tirtouga | 63 | Mar Gélido |  |  |  | Tirtouga at the Frigid Sea |
| fijo | Avalugg | 65 | Mar Gélido |  |  |  | Avalugg at the Frigid Sea |
| fijo | Walrein | 68 | Mar Gélido |  |  |  | Walrein at the Frigid Sea |
| fijo | Carracosta | 67 | Mar Gélido |  |  |  | Carracosta at the Frigid Sea |
| fijo | Pincurchin | 65 | Mar Gélido |  |  |  | Pincurchin at the Frigid Sea |
| fijo | Golurk | 65 | Mar Gélido |  |  |  | Golurk at the Frigid Sea (c), Three-Point Pass |
| fijo | Magmortar | 68 | Mar Gélido |  |  |  | Magmortar at Frigid Sea (c), Ballimere Lake |
| fijo | Electivire | 68 | Mar Gélido |  |  |  | Electivire at the Frigid Sea, Three-Point Pass, Ballimere Lake |
| fijo | Hatterene | 67 | Mar Gélido |  |  |  | Hatterene at the Frigid Sea, Ballimere Lake |
| fijo | Dragapult | 68 | Encrucijada Tresvías |  |  |  | Dragapult in Three-Point Pass |
| fijo | Audino | 62 | Lago Bolaguna |  |  |  | Audino at Ballimere Lake |
| fijo | Vanilluxe | 67 | Lago Bolaguna |  |  |  | Vanilluxe at Ballimere Lake |
| fijo | Corviknight | 68 | Lago Bolaguna |  |  |  | Corviknight at Ballimere Lake |
| fijo | Obstagoon | 68 | Lago Bolaguna |  |  |  | Obstagoon at Ballimere Lake |
| fijo | Noivern | 67 | Lago Bolaguna |  |  |  | Noivern at Ballimere Lake |
| fijo | Whimsicott | 65 | Lago Bolaguna |  |  |  | Whimsicott at Ballimere Lake |
| fijo | Boltund | 67 | Lago Bolaguna |  |  |  | Boltund at Ballimere Lake |
| fijo | Eldegoss | 65 | Lago Bolaguna |  |  |  | Eldegoss at Ballimere Lake |
| fijo | Tyrunt | 63 | Lago Bolaguna |  |  |  | Tyrunt at Ballimere Lake |
| fijo | Shuckle | 65 | Lago Bolaguna |  |  |  | Shuckle at Ballimere Lake |
| fijo | Greedent | 68 | Lago Bolaguna |  |  |  | Greedent at Ballimere Lake |
| fijo | Morpeko | 65 | Lago Bolaguna |  |  |  | Morpeko at Ballimere Lake |
| fijo | Galvantula | 67 | Lago Bolaguna |  |  |  | Galvantula at Ballimere Lake |
| fijo | Coalossal | 68 | Lago Bolaguna |  |  |  | Coalossal at Ballimere Lake |
| fijo | Tyrantrum | 69 | Lago Bolaguna |  |  |  | Tyrantrum at Ballimere Lake |
| fijo | Audino | 65 | Lago Bolaguna |  |  |  | Audino at Ballimere Lake |
| fijo | Aron | 63 | Lago Bolaguna |  |  |  | Aron at Ballimere Lake |
| fijo | Dragonite | 70 | Lago Bolaguna |  |  |  | Dragonite at Ballimere Lake |
| fijo | Armaldo | 67 | Lago Bolaguna |  |  |  | Armaldo at Ballimere Lake |
| fijo | Anorith | 63 | Lago Bolaguna |  |  |  | Anorith at Ballimere Lake |
| fijo | Relicanth | 65 | Lago Bolaguna |  |  |  | Relicanth at Ballimere Lake |
| fijo | Dratini | 63 | Lago Bolaguna |  |  |  | Dratini at Ballimere Lake |
| fijo | Dragonair | 65 | Lago Bolaguna |  |  |  | Dragonair at Ballimere Lake |
| fijo | Cryogonal | 65 | Lago Bolaguna |  |  |  | Cryogonal at Ballimere Lake |
| fijo | Noivern | 67 | Gruta del Lago |  |  |  | Noivern in Lakeside Cave |
| fijo | Aggron | 68 | Gruta del Lago |  |  |  | Aggron in Lakeside Cave |
| fijo | Ferrothorn | 67 | Gruta del Lago |  |  |  | Ferrothorn in Lakeside Cave |
| fijo | Lairon | 63 | Gruta del Lago |  |  |  | Lairon in Lakeside Cave |
| fijo | Coalossal | 68 | Gruta del Lago |  |  |  | Coalossal in Lakeside Cave |
| fijo | Greedent | 68 | Colina del Maxiárbol |  |  |  | Greedent at Dyna Tree Hill |
| fijo | Zacian | 70 | Corona de la Torre | Espada Santa, Danza Espada, Cabeza de Hierro, Triturar |  | sí | Zacian |
| fijo | Shiftry | 34 | Arboleda Claroscuro |  |  | sí | Shiftry in the Dappled Grove |
| fijo | Kommo-o | 60 | Cuenca Polvorienta |  |  | sí | Kommo-o in Dusty Bowl |
| fijo | Scraggy | 20 | Humedal Frescor |  |  | sí | Scraggy in the Soothing Wetlands |
| fijo | Passimian | 26 | Bosque Concentración |  |  | sí | Passimian in the Forest of Focus |
| fijo | Pinsir | 26 | Bosque Concentración |  |  | sí | Pinsir in the Forest of Focus |
| fijo | Shelmet | 20 | Bosque Concentración |  |  | sí | Shelmet in the Forest of Focus |
| fijo | Rockruff | 22 | Cueva Contienda |  |  | sí | Rockruff on Challenge Road, Brawlers' Cave (c) |
| fijo | Scrafty | 26 | Cueva Contienda |  |  | sí | Scrafty on Challenge Road, Brawlers' Cave (c), Training Lowlands |
| fijo | Pinsir | 26 | Ruta Desafío |  |  | sí | Pinsir on Challenge Road |
| fijo | Jangmo-o | 22 | Ruta Desafío |  |  | sí | Jangmo-o on Challenge Road |
| fijo | Braviary | 26 | Ruta Desafío |  |  | sí | Braviary on Challenge Road |
| fijo | Pinsir | 28 | Llano Entrenamiento |  |  | sí | Pinsir in the Training Lowlands |
| fijo | Jangmo-o | 22 | Llano Entrenamiento |  |  | sí | Jangmo-o in Training Lowlands |
| fijo | Braviary | 42 | Cuenca Arenosa |  |  | sí | Braviary in the Potbottom Desert |
| fijo | Gothitelle | 65 | Campo Deslizante |  |  | sí | Gothitelle on Slippery Slope, Frostpoint Field |
| fijo | Stonjourner | 63 | Lecho del Gigante |  |  | sí | Stonjourner in the Giant's Bed |
| fijo | Darmanitan (forma 2) | 67 | Desfiladero Nevado |  |  | sí | Darmanitan-2 on Snowslide Slope |
| fijo | Bagon | 65 | Túnel Ascensión |  |  | sí | Bagon in the Tunnel to the Top |
| fijo | Salamence | 68 | Túnel Ascensión |  |  | sí | Salamence in the Tunnel to the Top |
| fijo | Salamence | 68 | Senda Blancacima |  |  | sí | Salamence on the Path to the Peak |
| fijo | Omanyte | 63 | Suela del Gigante |  |  | sí | Omanyte at the Giant's Foot |
| fijo | Hydreigon | 68 | Grutas Sonamar |  |  | sí | Hydreigon in Roaring-Sea Caves, weather from Frigid Sea |
| fijo | Omastar | 68 | Grutas Sonamar |  |  | sí | Omastar in Roaring-Sea Caves |
| fijo | Indeedee | 65 | Lago Bolaguna |  |  | sí | Indeedee at Ballimere Lake |

## 8. MT, DT y tutores

Qué Pokémon aprende cada una: campos `mt`, `dt`, `tutor_tipo` y `tutor_especial` de `json/pokemon.json`.

| MT | Movimiento | DT | Movimiento |
|---|---|---|---|
| MT00 | Megapuño | DT00 | Danza Espada |
| MT01 | Megapatada | DT01 | Golpe Cuerpo |
| MT02 | Día de Pago | DT02 | Lanzallamas |
| MT03 | Puño Fuego | DT03 | Hidrobomba |
| MT04 | Puño Hielo | DT04 | Surf |
| MT05 | Puño Trueno | DT05 | Rayo Hielo |
| MT06 | Vuelo | DT06 | Ventisca |
| MT07 | Pin Misil | DT07 | Patada Baja |
| MT08 | Hiperrayo | DT08 | Rayo |
| MT09 | Gigaimpacto | DT09 | Trueno |
| MT10 | Hoja Mágica | DT10 | Terremoto |
| MT11 | Rayo Solar | DT11 | Psíquico |
| MT12 | Cuchilla Solar | DT12 | Agilidad |
| MT13 | Giro Fuego | DT13 | Foco Energía |
| MT14 | Onda Trueno | DT14 | Metrónomo |
| MT15 | Excavar | DT15 | Llamarada |
| MT16 | Chirrido | DT16 | Cascada |
| MT17 | Pantalla de Luz | DT17 | Amnesia |
| MT18 | Reflejo | DT18 | Chupavidas |
| MT19 | Velo Sagrado | DT19 | Triataque |
| MT20 | Autodestrucción | DT20 | Sustituto |
| MT21 | Descanso | DT21 | Inversión |
| MT22 | Avalancha | DT22 | Bomba Lodo |
| MT23 | Ladrón | DT23 | Púas |
| MT24 | Ronquido | DT24 | Enfado |
| MT25 | Protección | DT25 | Psicocarga |
| MT26 | Cara Susto | DT26 | Aguante |
| MT27 | Viento Hielo | DT27 | Sonámbulo |
| MT28 | Gigadrenado | DT28 | Megacuerno |
| MT29 | Encanto | DT29 | Relevo |
| MT30 | Ala de Acero | DT30 | Otra Vez |
| MT31 | Atracción | DT31 | Cola Férrea |
| MT32 | Tormenta Arena | DT32 | Triturar |
| MT33 | Danza Lluvia | DT33 | Bola Sombra |
| MT34 | Día Soleado | DT34 | Premonición |
| MT35 | Granizo | DT35 | Alboroto |
| MT36 | Torbellino | DT36 | Onda Ígnea |
| MT37 | Paliza | DT37 | Mofa |
| MT38 | Fuego Fatuo | DT38 | Truco |
| MT39 | Imagen | DT39 | Fuerza Bruta |
| MT40 | Meteoros | DT40 | Intercambio |
| MT41 | Refuerzo | DT41 | Patada Ígnea |
| MT42 | Desquite | DT42 | Vozarrón |
| MT43 | Demolición | DT43 | Sofoco |
| MT44 | Sellar | DT44 | Masa Cósmica |
| MT45 | Buceo | DT45 | Agua Lodosa |
| MT46 | Meteorobola | DT46 | Defensa Férrea |
| MT47 | Llanto Falso | DT47 | Garra Dragón |
| MT48 | Tumba Rocas | DT48 | Corpulencia |
| MT49 | Bucle Arena | DT49 | Paz Mental |
| MT50 | Semilladora | DT50 | Hoja Aguda |
| MT51 | Carámbano | DT51 | Danza Dragón |
| MT52 | Bote | DT52 | Giro Bola |
| MT53 | Disparo Lodo | DT53 | A Bocajarro |
| MT54 | Pedrada | DT54 | Púas Tóxicas |
| MT55 | Salmuera | DT55 | Envite Ígneo |
| MT56 | Ida y Vuelta | DT56 | Esfera Aural |
| MT57 | Vendetta | DT57 | Puya Nociva |
| MT58 | Buena Baza | DT58 | Pulso Umbrío |
| MT59 | Lanzamiento | DT59 | Bomba Germen |
| MT60 | Cambiafuerza | DT60 | Tijera X |
| MT61 | Cambiadefensa | DT61 | Zumbido |
| MT62 | Cambiavelocidad | DT62 | Pulso Dragón |
| MT63 | Puño Drenaje | DT63 | Joya de Luz |
| MT64 | Alud | DT64 | Onda Certera |
| MT65 | Garra Umbría | DT65 | Energibola |
| MT66 | Colmillo Rayo | DT66 | Pájaro Osado |
| MT67 | Colmillo Hielo | DT67 | Tierra Viva |
| MT68 | Colmillo Ígneo | DT68 | Maquinación |
| MT69 | Psicocorte | DT69 | Cabezazo Zen |
| MT70 | Espacio Raro | DT70 | Cañón Resplandor |
| MT71 | Zona Extraña | DT71 | Lluevehojas |
| MT72 | Zona Mágica | DT72 | Latigazo |
| MT73 | Veneno X | DT73 | Lanzamugre |
| MT74 | Carga Tóxica | DT74 | Cabeza de Hierro |
| MT75 | Puntapié | DT75 | Roca Afilada |
| MT76 | Canon | DT76 | Trampa Rocas |
| MT77 | Infortunio | DT77 | Hierba Lazo |
| MT78 | Acróbata | DT78 | Onda Tóxica |
| MT79 | Represalia | DT79 | Cuerpo Pesado |
| MT80 | Voltiocambio | DT80 | Bola Voltio |
| MT81 | Terratemblor | DT81 | Juego Sucio |
| MT82 | Electrotela | DT82 | Poder Reserva |
| MT83 | Concha Filo | DT83 | Cambio de Banda |
| MT84 | Plumerazo | DT84 | Escaldar |
| MT85 | Alarido | DT85 | Avivar |
| MT86 | Golpe Fantasma | DT86 | Voltio Cruel |
| MT87 | Beso Drenaje | DT87 | Taladradora |
| MT88 | Campo de Hierba | DT88 | Golpe Calor |
| MT89 | Campo de Niebla | DT89 | Vendaval |
| MT90 | Campo Eléctrico | DT90 | Carantoña |
| MT91 | Campo Psíquico | DT91 | Trampa Venenosa |
| MT92 | Llama Embrujada | DT92 | Brillo Mágico |
| MT93 | Onda Anómala | DT93 | Lariat Oscuro |
| MT94 | Falso Tortazo | DT94 | Fuerza Equina |
| MT95 | Tajo Aéreo | DT95 | Golpe Mordaza |
| MT96 | Cuerno Certero | DT96 | Bola de Polen |
| MT97 | Giro Vil | DT97 | Psicocolmillo |
| MT98 | Pataleta | DT98 | Hidroariete |
| MT99 | Vasto Impacto | DT99 | Plancha Corporal |

Tutores de tipo (Ciudad Artejo): .

Tutores especiales (Isla de la Armadura, DLC): Pulso de Campo, Envidia Ardiente, Viraje, Alto Voltaje, Fitoimpulso, Triple Axel, Motivación, Gas Corrosivo, Arenas Ardientes, Ala Bis, Vasta Fuerza, Golpe Rastrero, Rayo Meteórico, Poltergeist, Ráfaga Escamas, Desahogo, Allanador Férreo, Bruma Explosiva.

## 9. Movimientos

Solo los que se pueden usar en Espada/Escudo (PKHeX marca como no usables los que el juego tiene pero no deja aprender). Números de PokeAPI.

| ID | Movimiento | Tipo | Clase | Pot. | Prec. | PP | Prio. | MT/DT |
|---|---|---|---|---|---|---|---|---|
| 1 | Destructor | Normal | Físico | 40 | 100 | 35 |  |  |
| 5 | Megapuño | Normal | Físico | 80 | 85 | 20 |  | MT00 |
| 6 | Día de Pago | Normal | Físico | 40 | 100 | 20 |  | MT02 |
| 7 | Puño Fuego | Fuego | Físico | 75 | 100 | 15 |  | MT03 |
| 8 | Puño Hielo | Hielo | Físico | 75 | 100 | 15 |  | MT04 |
| 9 | Puño Trueno | Eléctrico | Físico | 75 | 100 | 15 |  | MT05 |
| 10 | Arañazo | Normal | Físico | 40 | 100 | 35 |  |  |
| 11 | Agarre | Normal | Físico | 55 | 100 | 30 |  |  |
| 12 | Guillotina | Normal | Físico | — | 30 | 5 |  |  |
| 14 | Danza Espada | Normal | Estado | — | — | 20 |  | DT00 |
| 15 | Corte | Normal | Físico | 50 | 95 | 30 |  |  |
| 16 | Tornado | Volador | Especial | 40 | 100 | 35 |  |  |
| 17 | Ataque Ala | Volador | Físico | 60 | 100 | 35 |  |  |
| 18 | Remolino | Normal | Estado | — | — | 20 | -6 |  |
| 19 | Vuelo | Volador | Físico | 90 | 95 | 15 |  | MT06 |
| 20 | Atadura | Normal | Físico | 15 | 85 | 20 |  |  |
| 21 | Atizar | Normal | Físico | 80 | 75 | 20 |  |  |
| 22 | Látigo Cepa | Planta | Físico | 45 | 100 | 25 |  |  |
| 23 | Pisotón | Normal | Físico | 65 | 100 | 20 |  |  |
| 24 | Doble Patada | Lucha | Físico | 30 | 100 | 30 |  |  |
| 25 | Megapatada | Normal | Físico | 120 | 75 | 5 |  | MT01 |
| 28 | Ataque Arena | Tierra | Estado | — | 100 | 15 |  |  |
| 29 | Golpe Cabeza | Normal | Físico | 70 | 100 | 15 |  |  |
| 30 | Cornada | Normal | Físico | 65 | 100 | 25 |  |  |
| 31 | Ataque Furia | Normal | Físico | 15 | 85 | 20 |  |  |
| 32 | Perforador | Normal | Físico | — | 30 | 5 |  |  |
| 33 | Placaje | Normal | Físico | 40 | 100 | 35 |  |  |
| 34 | Golpe Cuerpo | Normal | Físico | 85 | 100 | 15 |  | DT01 |
| 35 | Constricción | Normal | Físico | 15 | 90 | 20 |  |  |
| 36 | Derribo | Normal | Físico | 90 | 85 | 20 |  |  |
| 37 | Saña | Normal | Físico | 120 | 100 | 10 |  |  |
| 38 | Doble Filo | Normal | Físico | 120 | 100 | 15 |  |  |
| 39 | Agitacola | Normal | Estado | — | 100 | 30 |  |  |
| 40 | Picotazo Veneno | Veneno | Físico | 15 | 100 | 35 |  |  |
| 42 | Pin Misil | Bicho | Físico | 25 | 95 | 20 |  | MT07 |
| 43 | Malicioso | Normal | Estado | — | 100 | 30 |  |  |
| 44 | Mordisco | Siniestro | Físico | 60 | 100 | 25 |  |  |
| 45 | Gruñido | Normal | Estado | — | 100 | 40 |  |  |
| 46 | Rugido | Normal | Estado | — | — | 20 | -6 |  |
| 47 | Canto | Normal | Estado | — | 55 | 15 |  |  |
| 48 | Supersónico | Normal | Estado | — | 55 | 20 |  |  |
| 50 | Anulación | Normal | Estado | — | 100 | 20 |  |  |
| 51 | Ácido | Veneno | Especial | 40 | 100 | 30 |  |  |
| 52 | Ascuas | Fuego | Especial | 40 | 100 | 25 |  |  |
| 53 | Lanzallamas | Fuego | Especial | 90 | 100 | 15 |  | DT02 |
| 54 | Neblina | Hielo | Estado | — | — | 30 |  |  |
| 55 | Pistola Agua | Agua | Especial | 40 | 100 | 25 |  |  |
| 56 | Hidrobomba | Agua | Especial | 110 | 80 | 5 |  | DT03 |
| 57 | Surf | Agua | Especial | 90 | 100 | 15 |  | DT04 |
| 58 | Rayo Hielo | Hielo | Especial | 90 | 100 | 10 |  | DT05 |
| 59 | Ventisca | Hielo | Especial | 110 | 70 | 5 |  | DT06 |
| 60 | Psicorrayo | Psíquico | Especial | 65 | 100 | 20 |  |  |
| 61 | Rayo Burbuja | Agua | Especial | 65 | 100 | 20 |  |  |
| 62 | Rayo Aurora | Hielo | Especial | 65 | 100 | 20 |  |  |
| 63 | Hiperrayo | Normal | Especial | 150 | 90 | 5 |  | MT08 |
| 64 | Picotazo | Volador | Físico | 35 | 100 | 35 |  |  |
| 65 | Pico Taladro | Volador | Físico | 80 | 100 | 20 |  |  |
| 66 | Sumisión | Lucha | Físico | 80 | 80 | 20 |  |  |
| 67 | Patada Baja | Lucha | Físico | — | 100 | 20 |  | DT07 |
| 68 | Contraataque | Lucha | Físico | — | 100 | 20 | -5 |  |
| 69 | Sísmico | Lucha | Físico | — | 100 | 20 |  |  |
| 70 | Fuerza | Normal | Físico | 80 | 100 | 15 |  |  |
| 71 | Absorber | Planta | Especial | 20 | 100 | 25 |  |  |
| 72 | Megaagotar | Planta | Especial | 40 | 100 | 15 |  |  |
| 73 | Drenadoras | Planta | Estado | — | 90 | 10 |  |  |
| 74 | Desarrollo | Normal | Estado | — | — | 20 |  |  |
| 75 | Hoja Afilada | Planta | Físico | 55 | 95 | 25 |  |  |
| 76 | Rayo Solar | Planta | Especial | 120 | 100 | 10 |  | MT11 |
| 77 | Polvo Veneno | Veneno | Estado | — | 75 | 35 |  |  |
| 78 | Paralizador | Planta | Estado | — | 75 | 30 |  |  |
| 79 | Somnífero | Planta | Estado | — | 75 | 15 |  |  |
| 80 | Danza Pétalo | Planta | Especial | 120 | 100 | 10 |  |  |
| 81 | Disparo Demora | Bicho | Estado | — | 95 | 40 |  |  |
| 83 | Giro Fuego | Fuego | Especial | 35 | 85 | 15 |  | MT13 |
| 84 | Impactrueno | Eléctrico | Especial | 40 | 100 | 30 |  |  |
| 85 | Rayo | Eléctrico | Especial | 90 | 100 | 15 |  | DT08 |
| 86 | Onda Trueno | Eléctrico | Estado | — | 90 | 20 |  | MT14 |
| 87 | Trueno | Eléctrico | Especial | 110 | 70 | 10 |  | DT09 |
| 88 | Lanzarrocas | Roca | Físico | 50 | 90 | 15 |  |  |
| 89 | Terremoto | Tierra | Físico | 100 | 100 | 10 |  | DT10 |
| 90 | Fisura | Tierra | Físico | — | 30 | 5 |  |  |
| 91 | Excavar | Tierra | Físico | 80 | 100 | 10 |  | MT15 |
| 92 | Tóxico | Veneno | Estado | — | 90 | 10 |  |  |
| 93 | Confusión | Psíquico | Especial | 50 | 100 | 25 |  |  |
| 94 | Psíquico | Psíquico | Especial | 90 | 100 | 10 |  | DT11 |
| 95 | Hipnosis | Psíquico | Estado | — | 60 | 20 |  |  |
| 97 | Agilidad | Psíquico | Estado | — | — | 30 |  | DT12 |
| 98 | Ataque Rápido | Normal | Físico | 40 | 100 | 30 | 1 |  |
| 100 | Teletransporte | Psíquico | Estado | — | — | 20 | -6 |  |
| 101 | Tinieblas | Fantasma | Especial | — | 100 | 15 |  |  |
| 102 | Mimético | Normal | Estado | — | — | 10 |  |  |
| 103 | Chirrido | Normal | Estado | — | 85 | 40 |  | MT16 |
| 104 | Doble Equipo | Normal | Estado | — | — | 15 |  |  |
| 105 | Recuperación | Normal | Estado | — | — | 10 |  |  |
| 106 | Fortaleza | Normal | Estado | — | — | 30 |  |  |
| 107 | Reducción | Normal | Estado | — | — | 10 |  |  |
| 108 | Pantalla de Humo | Normal | Estado | — | 100 | 20 |  |  |
| 109 | Rayo Confuso | Fantasma | Estado | — | 100 | 10 |  |  |
| 110 | Refugio | Agua | Estado | — | — | 40 |  |  |
| 111 | Rizo Defensa | Normal | Estado | — | — | 40 |  |  |
| 113 | Pantalla de Luz | Psíquico | Estado | — | — | 30 |  | MT17 |
| 114 | Niebla | Hielo | Estado | — | — | 30 |  |  |
| 115 | Reflejo | Psíquico | Estado | — | — | 20 |  | MT18 |
| 116 | Foco Energía | Normal | Estado | — | — | 30 |  | DT13 |
| 118 | Metrónomo | Normal | Estado | — | — | 10 |  | DT14 |
| 120 | Autodestrucción | Normal | Físico | 200 | 100 | 5 |  | MT20 |
| 122 | Lengüetazo | Fantasma | Físico | 30 | 100 | 30 |  |  |
| 123 | Polución | Veneno | Especial | 30 | 70 | 20 |  |  |
| 124 | Residuos | Veneno | Especial | 65 | 100 | 20 |  |  |
| 126 | Llamarada | Fuego | Especial | 110 | 85 | 5 |  | DT15 |
| 127 | Cascada | Agua | Físico | 80 | 100 | 15 |  | DT16 |
| 129 | Meteoros | Normal | Especial | 60 | — | 20 |  | MT40 |
| 130 | Cabezazo | Normal | Físico | 130 | 100 | 10 |  |  |
| 133 | Amnesia | Psíquico | Estado | — | — | 20 |  | DT17 |
| 134 | Kinético | Psíquico | Estado | — | 80 | 15 |  |  |
| 135 | Ovocuración | Normal | Estado | — | — | 10 |  |  |
| 136 | Pat. Salto Alta | Lucha | Físico | 130 | 90 | 10 |  |  |
| 137 | Deslumbrar | Normal | Estado | — | 100 | 30 |  |  |
| 138 | Comesueños | Psíquico | Especial | 100 | 100 | 15 |  |  |
| 139 | Gas Venenoso | Veneno | Estado | — | 90 | 40 |  |  |
| 141 | Chupavidas | Bicho | Físico | 80 | 100 | 10 |  | DT18 |
| 142 | Beso Amoroso | Normal | Estado | — | 75 | 10 |  |  |
| 143 | Ataque Aéreo | Volador | Físico | 140 | 90 | 5 |  |  |
| 144 | Transformación | Normal | Estado | — | — | 10 |  |  |
| 147 | Espora | Planta | Estado | — | 100 | 15 |  |  |
| 150 | Salpicadura | Normal | Estado | — | — | 40 |  |  |
| 151 | Armadura Ácida | Veneno | Estado | — | — | 20 |  |  |
| 152 | Martillazo | Agua | Físico | 100 | 90 | 10 |  |  |
| 153 | Explosión | Normal | Físico | 250 | 100 | 5 |  |  |
| 154 | Golpes Furia | Normal | Físico | 18 | 80 | 15 |  |  |
| 155 | Huesomerang | Tierra | Físico | 50 | 90 | 10 |  |  |
| 156 | Descanso | Psíquico | Estado | — | — | 10 |  | MT21 |
| 157 | Avalancha | Roca | Físico | 75 | 90 | 10 |  | MT22 |
| 160 | Conversión | Normal | Estado | — | — | 30 |  |  |
| 161 | Triataque | Normal | Especial | 80 | 100 | 10 |  | DT19 |
| 162 | Superdiente | Normal | Físico | — | 90 | 10 |  |  |
| 163 | Cuchillada | Normal | Físico | 70 | 100 | 20 |  |  |
| 164 | Sustituto | Normal | Estado | — | — | 10 |  | DT20 |
| 165 | Forcejeo | Normal | Físico | 50 | — | 1 |  |  |
| 167 | Triple Patada | Lucha | Físico | 10 | 90 | 10 |  |  |
| 168 | Ladrón | Siniestro | Físico | 60 | 100 | 25 |  | MT23 |
| 170 | Telépata | Normal | Estado | — | — | 5 |  |  |
| 172 | Rueda Fuego | Fuego | Físico | 60 | 100 | 25 |  |  |
| 173 | Ronquido | Normal | Especial | 50 | 100 | 15 |  | MT24 |
| 174 | Maldición | Fantasma | Estado | — | — | 10 |  |  |
| 175 | Azote | Normal | Físico | — | 100 | 15 |  |  |
| 176 | Conversión 2 | Normal | Estado | — | — | 30 |  |  |
| 177 | Aerochorro | Volador | Especial | 100 | 95 | 5 |  |  |
| 178 | Esporagodón | Planta | Estado | — | 100 | 40 |  |  |
| 179 | Inversión | Lucha | Físico | — | 100 | 15 |  | DT21 |
| 180 | Rencor | Fantasma | Estado | — | 100 | 10 |  |  |
| 181 | Nieve Polvo | Hielo | Especial | 40 | 100 | 25 |  |  |
| 182 | Protección | Normal | Estado | — | — | 10 | 4 | MT25 |
| 183 | Ultrapuño | Lucha | Físico | 40 | 100 | 30 | 1 |  |
| 184 | Cara Susto | Normal | Estado | — | 100 | 10 |  | MT26 |
| 186 | Beso Dulce | Hada | Estado | — | 75 | 10 |  |  |
| 187 | Tambor | Normal | Estado | — | — | 10 |  |  |
| 188 | Bomba Lodo | Veneno | Especial | 90 | 100 | 10 |  | DT22 |
| 189 | Bofetón Lodo | Tierra | Especial | 20 | 100 | 10 |  |  |
| 190 | Pulpocañón | Agua | Especial | 65 | 85 | 10 |  |  |
| 191 | Púas | Tierra | Estado | — | — | 20 |  | DT23 |
| 192 | Electrocañón | Eléctrico | Especial | 120 | 50 | 5 |  |  |
| 194 | Mismo Destino | Fantasma | Estado | — | — | 5 |  |  |
| 195 | Canto Mortal | Normal | Estado | — | — | 5 |  |  |
| 196 | Viento Hielo | Hielo | Especial | 55 | 95 | 15 |  | MT27 |
| 197 | Detección | Lucha | Estado | — | — | 5 | 4 |  |
| 198 | Ataque Óseo | Tierra | Físico | 25 | 90 | 10 |  |  |
| 199 | Fijar Blanco | Normal | Estado | — | — | 5 |  |  |
| 200 | Enfado | Dragón | Físico | 120 | 100 | 10 |  | DT24 |
| 201 | Tormenta Arena | Roca | Estado | — | — | 10 |  | MT32 |
| 202 | Gigadrenado | Planta | Especial | 75 | 100 | 10 |  | MT28 |
| 203 | Aguante | Normal | Estado | — | — | 10 | 4 | DT26 |
| 204 | Encanto | Hada | Estado | — | 100 | 20 |  | MT29 |
| 205 | Rodar | Roca | Físico | 30 | 90 | 20 |  |  |
| 206 | Falso Tortazo | Normal | Físico | 40 | 100 | 40 |  | MT94 |
| 207 | Contoneo | Normal | Estado | — | 85 | 15 |  |  |
| 208 | Batido | Normal | Estado | — | — | 10 |  |  |
| 209 | Chispa | Eléctrico | Físico | 65 | 100 | 20 |  |  |
| 210 | Corte Furia | Bicho | Físico | 40 | 95 | 20 |  |  |
| 211 | Ala de Acero | Acero | Físico | 70 | 90 | 25 |  | MT30 |
| 212 | Mal de Ojo | Normal | Estado | — | — | 5 |  |  |
| 213 | Atracción | Normal | Estado | — | 100 | 15 |  | MT31 |
| 214 | Sonámbulo | Normal | Estado | — | — | 10 |  | DT27 |
| 215 | Cascabel Cura | Normal | Estado | — | — | 5 |  |  |
| 217 | Presente | Normal | Físico | — | 90 | 15 |  |  |
| 219 | Velo Sagrado | Normal | Estado | — | — | 25 |  | MT19 |
| 220 | Divide Dolor | Normal | Estado | — | — | 20 |  |  |
| 221 | Fuego Sagrado | Fuego | Físico | 100 | 95 | 5 |  |  |
| 223 | Puño Dinámico | Lucha | Físico | 100 | 50 | 5 |  |  |
| 224 | Megacuerno | Bicho | Físico | 120 | 85 | 10 |  | DT28 |
| 225 | Dragoaliento | Dragón | Especial | 60 | 100 | 20 |  |  |
| 226 | Relevo | Normal | Estado | — | — | 40 |  | DT29 |
| 227 | Otra Vez | Normal | Estado | — | 100 | 5 |  | DT30 |
| 229 | Giro Rápido | Normal | Físico | 50 | 100 | 40 |  |  |
| 230 | Dulce Aroma | Normal | Estado | — | 100 | 20 |  |  |
| 231 | Cola Férrea | Acero | Físico | 100 | 75 | 15 |  | DT31 |
| 232 | Garra Metal | Acero | Físico | 50 | 95 | 35 |  |  |
| 233 | Llave Vital | Lucha | Físico | 70 | — | 10 | -1 |  |
| 234 | Sol Matinal | Normal | Estado | — | — | 5 |  |  |
| 235 | Fotosíntesis | Planta | Estado | — | — | 5 |  |  |
| 236 | Luz Lunar | Hada | Estado | — | — | 5 |  |  |
| 238 | Tajo Cruzado | Lucha | Físico | 100 | 80 | 5 |  |  |
| 239 | Ciclón | Dragón | Especial | 40 | 100 | 20 |  |  |
| 240 | Danza Lluvia | Agua | Estado | — | — | 5 |  | MT33 |
| 241 | Día Soleado | Fuego | Estado | — | — | 5 |  | MT34 |
| 242 | Triturar | Siniestro | Físico | 80 | 100 | 15 |  | DT32 |
| 243 | Manto Espejo | Psíquico | Especial | — | 100 | 20 | -5 |  |
| 244 | Autosugestión | Normal | Estado | — | — | 10 |  |  |
| 245 | Veloc. Extrema | Normal | Físico | 80 | 100 | 5 | 2 |  |
| 246 | Poder Pasado | Roca | Especial | 60 | 100 | 5 |  |  |
| 247 | Bola Sombra | Fantasma | Especial | 80 | 100 | 15 |  | DT33 |
| 248 | Premonición | Psíquico | Especial | 120 | 100 | 10 |  | DT34 |
| 249 | Golpe Roca | Lucha | Físico | 40 | 100 | 15 |  |  |
| 250 | Torbellino | Agua | Especial | 35 | 85 | 15 |  | MT36 |
| 251 | Paliza | Siniestro | Físico | — | 100 | 10 |  | MT37 |
| 252 | Sorpresa | Normal | Físico | 40 | 100 | 10 | 3 |  |
| 253 | Alboroto | Normal | Especial | 90 | 100 | 10 |  | DT35 |
| 254 | Reserva | Normal | Estado | — | — | 20 |  |  |
| 255 | Escupir | Normal | Especial | — | 100 | 10 |  |  |
| 256 | Tragar | Normal | Estado | — | — | 10 |  |  |
| 257 | Onda Ígnea | Fuego | Especial | 95 | 90 | 10 |  | DT36 |
| 258 | Granizo | Hielo | Estado | — | — | 10 |  | MT35 |
| 259 | Tormento | Siniestro | Estado | — | 100 | 15 |  |  |
| 260 | Camelo | Siniestro | Estado | — | 100 | 15 |  |  |
| 261 | Fuego Fatuo | Fuego | Estado | — | 85 | 15 |  | MT38 |
| 262 | Legado | Siniestro | Estado | — | 100 | 10 |  |  |
| 263 | Imagen | Normal | Físico | 70 | 100 | 20 |  | MT39 |
| 264 | Puño Certero | Lucha | Físico | 150 | 100 | 20 | -3 |  |
| 266 | Señuelo | Normal | Estado | — | — | 20 | 2 |  |
| 267 | Adaptación | Normal | Estado | — | — | 20 |  |  |
| 268 | Carga | Eléctrico | Estado | — | — | 20 |  |  |
| 269 | Mofa | Siniestro | Estado | — | 100 | 20 |  | DT37 |
| 270 | Refuerzo | Normal | Estado | — | — | 20 | 5 | MT41 |
| 271 | Truco | Psíquico | Estado | — | 100 | 10 |  | DT38 |
| 272 | Imitación | Psíquico | Estado | — | — | 10 |  |  |
| 273 | Deseo | Normal | Estado | — | — | 10 |  |  |
| 275 | Arraigo | Planta | Estado | — | — | 20 |  |  |
| 276 | Fuerza Bruta | Lucha | Físico | 120 | 100 | 5 |  | DT39 |
| 277 | Capa Mágica | Psíquico | Estado | — | — | 15 | 4 |  |
| 278 | Reciclaje | Normal | Estado | — | — | 10 |  |  |
| 279 | Desquite | Lucha | Físico | 60 | 100 | 10 | -4 | MT42 |
| 280 | Demolición | Lucha | Físico | 75 | 100 | 15 |  | MT43 |
| 281 | Bostezo | Normal | Estado | — | — | 10 |  |  |
| 282 | Desarme | Siniestro | Físico | 65 | 100 | 20 |  |  |
| 283 | Esfuerzo | Normal | Físico | — | 100 | 5 |  |  |
| 284 | Estallido | Fuego | Especial | 150 | 100 | 5 |  |  |
| 285 | Intercambio | Psíquico | Estado | — | — | 10 |  | DT40 |
| 286 | Sellar | Psíquico | Estado | — | — | 10 |  | MT44 |
| 288 | Rabia | Fantasma | Estado | — | — | 5 |  |  |
| 291 | Buceo | Agua | Físico | 80 | 100 | 10 |  | MT45 |
| 292 | Empujón | Lucha | Físico | 15 | 100 | 20 |  |  |
| 295 | Resplandor | Psíquico | Especial | 95 | 100 | 5 |  |  |
| 296 | Bola Neblina | Psíquico | Especial | 70 | 100 | 5 |  |  |
| 297 | Danza Pluma | Volador | Estado | — | 100 | 15 |  |  |
| 298 | Danza Caos | Normal | Estado | — | 100 | 20 |  |  |
| 299 | Patada Ígnea | Fuego | Físico | 85 | 90 | 10 |  | DT41 |
| 303 | Relajo | Normal | Estado | — | — | 10 |  |  |
| 304 | Vozarrón | Normal | Especial | 90 | 100 | 10 |  | DT42 |
| 305 | Colmillo Veneno | Veneno | Físico | 50 | 100 | 15 |  |  |
| 306 | Garra Brutal | Normal | Físico | 75 | 95 | 10 |  |  |
| 307 | Anillo Ígneo | Fuego | Especial | 150 | 90 | 5 |  |  |
| 308 | Hidrocañón | Agua | Especial | 150 | 90 | 5 |  |  |
| 309 | Puño Meteoro | Acero | Físico | 90 | 90 | 10 |  |  |
| 310 | Impresionar | Fantasma | Físico | 30 | 100 | 15 |  |  |
| 311 | Meteorobola | Normal | Especial | 50 | 100 | 10 |  | MT46 |
| 312 | Aromaterapia | Planta | Estado | — | — | 5 |  |  |
| 313 | Llanto Falso | Siniestro | Estado | — | 100 | 20 |  | MT47 |
| 314 | Aire Afilado | Volador | Especial | 60 | 95 | 25 |  |  |
| 315 | Sofoco | Fuego | Especial | 130 | 90 | 5 |  | DT43 |
| 317 | Tumba Rocas | Roca | Físico | 60 | 95 | 15 |  | MT48 |
| 319 | Eco Metálico | Acero | Estado | — | 85 | 40 |  |  |
| 321 | Cosquillas | Normal | Estado | — | 100 | 20 |  |  |
| 322 | Masa Cósmica | Psíquico | Estado | — | — | 20 |  | DT44 |
| 323 | Salpicar | Agua | Especial | 150 | 100 | 5 |  |  |
| 325 | Puño Sombra | Fantasma | Físico | 60 | — | 20 |  |  |
| 326 | Paranormal | Psíquico | Especial | 80 | 100 | 20 |  |  |
| 328 | Bucle Arena | Tierra | Físico | 35 | 85 | 15 |  | MT49 |
| 329 | Frío Polar | Hielo | Especial | — | 30 | 5 |  |  |
| 330 | Agua Lodosa | Agua | Especial | 90 | 85 | 10 |  | DT45 |
| 331 | Semilladora | Planta | Físico | 25 | 100 | 30 |  | MT50 |
| 332 | Golpe Aéreo | Volador | Físico | 60 | — | 20 |  |  |
| 333 | Carámbano | Hielo | Físico | 25 | 100 | 30 |  | MT51 |
| 334 | Defensa Férrea | Acero | Estado | — | — | 15 |  | DT46 |
| 335 | Bloqueo | Normal | Estado | — | — | 5 |  |  |
| 336 | Aullido | Normal | Estado | — | — | 40 |  |  |
| 337 | Garra Dragón | Dragón | Físico | 80 | 100 | 15 |  | DT47 |
| 338 | Planta Feroz | Planta | Especial | 150 | 90 | 5 |  |  |
| 339 | Corpulencia | Lucha | Estado | — | — | 20 |  | DT48 |
| 340 | Bote | Volador | Físico | 85 | 85 | 5 |  | MT52 |
| 341 | Disparo Lodo | Tierra | Especial | 55 | 95 | 15 |  | MT53 |
| 342 | Cola Veneno | Veneno | Físico | 50 | 100 | 25 |  |  |
| 343 | Antojo | Normal | Físico | 60 | 100 | 25 |  |  |
| 344 | Placaje Eléc | Eléctrico | Físico | 120 | 100 | 15 |  |  |
| 345 | Hoja Mágica | Planta | Especial | 60 | — | 20 |  | MT10 |
| 347 | Paz Mental | Psíquico | Estado | — | — | 20 |  | DT49 |
| 348 | Hoja Aguda | Planta | Físico | 90 | 100 | 15 |  | DT50 |
| 349 | Danza Dragón | Dragón | Estado | — | — | 20 |  | DT51 |
| 350 | Pedrada | Roca | Físico | 25 | 90 | 10 |  | MT54 |
| 351 | Onda Voltio | Eléctrico | Especial | 60 | — | 20 |  |  |
| 352 | Hidropulso | Agua | Especial | 60 | 100 | 20 |  |  |
| 353 | Deseo Oculto | Acero | Especial | 140 | 100 | 5 |  |  |
| 355 | Respiro | Volador | Estado | — | — | 10 |  |  |
| 356 | Gravedad | Psíquico | Estado | — | — | 5 |  |  |
| 359 | Machada | Lucha | Físico | 100 | 90 | 10 |  |  |
| 360 | Giro Bola | Acero | Físico | — | 100 | 5 |  | DT52 |
| 361 | Deseo Cura | Psíquico | Estado | — | — | 10 |  |  |
| 362 | Salmuera | Agua | Especial | 65 | 100 | 10 |  | MT55 |
| 364 | Amago | Normal | Físico | 30 | 100 | 10 | 2 |  |
| 365 | Picoteo | Volador | Físico | 60 | 100 | 20 |  |  |
| 366 | Viento Afín | Volador | Estado | — | — | 15 |  |  |
| 367 | Acupresión | Normal | Estado | — | — | 30 |  |  |
| 368 | Represión Metal | Acero | Físico | — | 100 | 10 |  |  |
| 369 | Ida y Vuelta | Bicho | Físico | 70 | 100 | 20 |  | MT56 |
| 370 | A Bocajarro | Lucha | Físico | 120 | 100 | 5 |  | DT53 |
| 371 | Vendetta | Siniestro | Físico | 50 | 100 | 10 |  | MT57 |
| 372 | Buena Baza | Siniestro | Físico | 60 | 100 | 10 |  | MT58 |
| 374 | Lanzamiento | Siniestro | Físico | — | 100 | 10 |  | MT59 |
| 375 | Psicocambio | Psíquico | Estado | — | 100 | 10 |  |  |
| 379 | Truco Fuerza | Psíquico | Estado | — | — | 10 |  |  |
| 380 | Bilis | Veneno | Estado | — | 100 | 10 |  |  |
| 383 | Copión | Normal | Estado | — | — | 20 |  |  |
| 384 | Cambiafuerza | Psíquico | Estado | — | — | 10 |  | MT60 |
| 385 | Cambiadefensa | Psíquico | Estado | — | — | 10 |  | MT61 |
| 387 | Última Baza | Normal | Físico | 140 | 100 | 5 |  |  |
| 388 | Abatidoras | Planta | Estado | — | 100 | 10 |  |  |
| 389 | Golpe Bajo | Siniestro | Físico | 70 | 100 | 5 | 1 |  |
| 390 | Púas Tóxicas | Veneno | Estado | — | — | 20 |  | DT54 |
| 392 | Acua Aro | Agua | Estado | — | — | 20 |  |  |
| 393 | Levitón | Eléctrico | Estado | — | — | 10 |  |  |
| 394 | Envite Ígneo | Fuego | Físico | 120 | 100 | 15 |  | DT55 |
| 395 | Palmeo | Lucha | Físico | 60 | 100 | 10 |  |  |
| 396 | Esfera Aural | Lucha | Especial | 80 | — | 20 |  | DT56 |
| 397 | Pulimento | Roca | Estado | — | — | 20 |  |  |
| 398 | Puya Nociva | Veneno | Físico | 80 | 100 | 20 |  | DT57 |
| 399 | Pulso Umbrío | Siniestro | Especial | 80 | 100 | 15 |  | DT58 |
| 400 | Tajo Umbrío | Siniestro | Físico | 70 | 100 | 15 |  |  |
| 401 | Acua Cola | Agua | Físico | 90 | 90 | 10 |  |  |
| 402 | Bomba Germen | Planta | Físico | 80 | 100 | 15 |  | DT59 |
| 403 | Tajo Aéreo | Volador | Especial | 75 | 95 | 15 |  | MT95 |
| 404 | Tijera X | Bicho | Físico | 80 | 100 | 15 |  | DT60 |
| 405 | Zumbido | Bicho | Especial | 90 | 100 | 10 |  | DT61 |
| 406 | Pulso Dragón | Dragón | Especial | 85 | 100 | 10 |  | DT62 |
| 407 | Carga Dragón | Dragón | Físico | 100 | 75 | 10 |  |  |
| 408 | Joya de Luz | Roca | Especial | 80 | 100 | 20 |  | DT63 |
| 409 | Puño Drenaje | Lucha | Físico | 75 | 100 | 10 |  | MT63 |
| 410 | Onda Vacío | Lucha | Especial | 40 | 100 | 30 | 1 |  |
| 411 | Onda Certera | Lucha | Especial | 120 | 70 | 5 |  | DT64 |
| 412 | Energibola | Planta | Especial | 90 | 100 | 10 |  | DT65 |
| 413 | Pájaro Osado | Volador | Físico | 120 | 100 | 15 |  | DT66 |
| 414 | Tierra Viva | Tierra | Especial | 90 | 100 | 10 |  | DT67 |
| 415 | Trapicheo | Siniestro | Estado | — | 100 | 10 |  |  |
| 416 | Gigaimpacto | Normal | Físico | 150 | 90 | 5 |  | MT09 |
| 417 | Maquinación | Siniestro | Estado | — | — | 20 |  | DT68 |
| 418 | Puño Bala | Acero | Físico | 40 | 100 | 30 | 1 |  |
| 419 | Alud | Hielo | Físico | 60 | 100 | 10 | -4 | MT64 |
| 420 | Esquirla Helada | Hielo | Físico | 40 | 100 | 30 | 1 |  |
| 421 | Garra Umbría | Fantasma | Físico | 70 | 100 | 15 |  | MT65 |
| 422 | Colmillo Rayo | Eléctrico | Físico | 65 | 95 | 15 |  | MT66 |
| 423 | Colmillo Hielo | Hielo | Físico | 65 | 95 | 15 |  | MT67 |
| 424 | Colmillo Ígneo | Fuego | Físico | 65 | 95 | 15 |  | MT68 |
| 425 | Sombra Vil | Fantasma | Físico | 40 | 100 | 30 | 1 |  |
| 427 | Psicocorte | Psíquico | Físico | 70 | 100 | 20 |  | MT69 |
| 428 | Cabezazo Zen | Psíquico | Físico | 80 | 90 | 15 |  | DT69 |
| 430 | Cañón Resplandor | Acero | Especial | 80 | 100 | 10 |  | DT70 |
| 432 | Despejar | Volador | Estado | — | — | 15 |  |  |
| 433 | Espacio Raro | Psíquico | Estado | — | — | 5 | -7 | MT70 |
| 434 | Cometa Draco | Dragón | Especial | 130 | 90 | 5 |  |  |
| 435 | Chispazo | Eléctrico | Especial | 80 | 100 | 15 |  |  |
| 436 | Humareda | Fuego | Especial | 80 | 100 | 15 |  |  |
| 437 | Lluevehojas | Planta | Especial | 130 | 90 | 5 |  | DT71 |
| 438 | Latigazo | Planta | Físico | 120 | 85 | 10 |  | DT72 |
| 439 | Romperrocas | Roca | Físico | 150 | 90 | 5 |  |  |
| 440 | Veneno X | Veneno | Físico | 70 | 100 | 20 |  | MT73 |
| 441 | Lanzamugre | Veneno | Físico | 120 | 80 | 5 |  | DT73 |
| 442 | Cabeza de Hierro | Acero | Físico | 80 | 100 | 15 |  | DT74 |
| 444 | Roca Afilada | Roca | Físico | 100 | 80 | 5 |  | DT75 |
| 446 | Trampa Rocas | Roca | Estado | — | — | 20 |  | DT76 |
| 447 | Hierba Lazo | Planta | Especial | — | 100 | 20 |  | DT77 |
| 450 | Picadura | Bicho | Físico | 60 | 100 | 20 |  |  |
| 451 | Rayo Carga | Eléctrico | Especial | 50 | 90 | 10 |  |  |
| 452 | Mazazo | Planta | Físico | 120 | 100 | 15 |  |  |
| 453 | Acua Jet | Agua | Físico | 40 | 100 | 20 | 1 |  |
| 454 | Al Ataque | Bicho | Físico | 90 | 100 | 15 |  |  |
| 455 | A Defender | Bicho | Estado | — | — | 10 |  |  |
| 457 | Testarazo | Roca | Físico | 150 | 80 | 5 |  |  |
| 458 | Doble Golpe | Normal | Físico | 35 | 90 | 10 |  |  |
| 459 | Distorsión | Dragón | Especial | 150 | 90 | 5 |  |  |
| 460 | Corte Vacío | Dragón | Especial | 100 | 95 | 5 |  |  |
| 461 | Danza Lunar | Psíquico | Estado | — | — | 10 |  |  |
| 462 | Agarrón | Normal | Físico | — | 100 | 5 |  |  |
| 463 | Lluvia Ígnea | Fuego | Especial | 100 | 75 | 5 |  |  |
| 467 | Golpe Umbrío | Fantasma | Físico | 120 | 100 | 5 |  |  |
| 468 | Afilagarras | Siniestro | Estado | — | — | 15 |  |  |
| 469 | Vasta Guardia | Roca | Estado | — | — | 10 | 3 |  |
| 470 | Isoguardia | Psíquico | Estado | — | — | 10 |  |  |
| 471 | Isofuerza | Psíquico | Estado | — | — | 10 |  |  |
| 472 | Zona Extraña | Psíquico | Estado | — | — | 10 |  | MT71 |
| 473 | Psicocarga | Psíquico | Especial | 80 | 100 | 10 |  | DT25 |
| 474 | Carga Tóxica | Veneno | Especial | 65 | 100 | 10 |  | MT74 |
| 475 | Aligerar | Acero | Estado | — | — | 15 |  |  |
| 476 | Polvo Ira | Bicho | Estado | — | — | 20 | 2 |  |
| 478 | Zona Mágica | Psíquico | Estado | — | — | 10 |  | MT72 |
| 479 | Antiaéreo | Roca | Físico | 50 | 100 | 15 |  |  |
| 480 | Llave Corsé | Lucha | Físico | 60 | 100 | 10 |  |  |
| 482 | Onda Tóxica | Veneno | Especial | 95 | 100 | 10 |  | DT78 |
| 483 | Danza Aleteo | Bicho | Estado | — | — | 20 |  |  |
| 484 | Cuerpo Pesado | Acero | Físico | — | 100 | 10 |  | DT79 |
| 486 | Bola Voltio | Eléctrico | Especial | — | 100 | 10 |  | DT80 |
| 487 | Empapar | Agua | Estado | — | 100 | 20 |  |  |
| 488 | Nitrocarga | Fuego | Físico | 50 | 100 | 20 |  |  |
| 489 | Enrosque | Veneno | Estado | — | — | 20 |  |  |
| 490 | Puntapié | Lucha | Físico | 65 | 100 | 20 |  | MT75 |
| 491 | Bomba Ácida | Veneno | Especial | 40 | 100 | 20 |  |  |
| 492 | Juego Sucio | Siniestro | Físico | 95 | 100 | 15 |  | DT81 |
| 493 | Onda Simple | Normal | Estado | — | 100 | 15 |  |  |
| 494 | Danza Amiga | Normal | Estado | — | 100 | 15 |  |  |
| 495 | Cede Paso | Normal | Estado | — | — | 15 |  |  |
| 496 | Canon | Normal | Especial | 60 | 100 | 15 |  | MT76 |
| 497 | Eco Voz | Normal | Especial | 40 | 100 | 15 |  |  |
| 499 | Niebla Clara | Veneno | Especial | 50 | — | 15 |  |  |
| 500 | Poder Reserva | Psíquico | Especial | 20 | 100 | 10 |  | DT82 |
| 501 | Anticipo | Lucha | Estado | — | — | 15 | 3 |  |
| 502 | Cambio de Banda | Psíquico | Estado | — | — | 15 | 2 | DT83 |
| 503 | Escaldar | Agua | Especial | 80 | 100 | 15 |  | DT84 |
| 504 | Rompecoraza | Normal | Estado | — | — | 15 |  |  |
| 505 | Pulso Cura | Psíquico | Estado | — | — | 10 |  |  |
| 506 | Infortunio | Fantasma | Especial | 65 | 100 | 10 |  | MT77 |
| 508 | Cambio de Marcha | Acero | Estado | — | — | 10 |  |  |
| 509 | Llave Giro | Lucha | Físico | 60 | 90 | 10 | -6 |  |
| 510 | Calcinación | Fuego | Especial | 60 | 100 | 15 |  |  |
| 511 | Último Lugar | Siniestro | Estado | — | 100 | 15 |  |  |
| 512 | Acróbata | Volador | Físico | 55 | 100 | 15 |  | MT78 |
| 513 | Clonatipo | Normal | Estado | — | — | 15 |  |  |
| 514 | Represalia | Normal | Físico | 70 | 100 | 5 |  | MT79 |
| 515 | Sacrificio | Lucha | Especial | — | 100 | 5 |  |  |
| 517 | Infierno | Fuego | Especial | 100 | 50 | 5 |  |  |
| 518 | Voto Agua | Agua | Especial | 80 | 100 | 10 |  |  |
| 519 | Voto Fuego | Fuego | Especial | 80 | 100 | 10 |  |  |
| 520 | Voto Planta | Planta | Especial | 80 | 100 | 10 |  |  |
| 521 | Voltiocambio | Eléctrico | Especial | 70 | 100 | 20 |  | MT80 |
| 522 | Estoicismo | Bicho | Especial | 50 | 100 | 20 |  |  |
| 523 | Terratemblor | Tierra | Físico | 60 | 100 | 20 |  | MT81 |
| 524 | Vaho Gélido | Hielo | Especial | 60 | 90 | 10 |  |  |
| 525 | Cola Dragón | Dragón | Físico | 60 | 90 | 10 | -6 |  |
| 526 | Avivar | Normal | Estado | — | — | 30 |  | DT85 |
| 527 | Electrotela | Eléctrico | Especial | 55 | 95 | 15 |  | MT82 |
| 528 | Voltio Cruel | Eléctrico | Físico | 90 | 100 | 15 |  | DT86 |
| 529 | Taladradora | Tierra | Físico | 80 | 95 | 10 |  | DT87 |
| 530 | Golpe Bis | Dragón | Físico | 40 | 90 | 15 |  |  |
| 532 | Asta Drenaje | Planta | Físico | 75 | 100 | 10 |  |  |
| 533 | Espada Santa | Lucha | Físico | 90 | 100 | 15 |  |  |
| 534 | Concha Filo | Agua | Físico | 75 | 95 | 10 |  | MT83 |
| 535 | Golpe Calor | Fuego | Físico | — | 100 | 10 |  | DT88 |
| 536 | Ciclón de Hojas | Planta | Especial | 65 | 90 | 10 |  |  |
| 538 | Rizo Algodón | Planta | Estado | — | — | 10 |  |  |
| 539 | Pulso Noche | Siniestro | Especial | 85 | 95 | 10 |  |  |
| 540 | Onda Mental | Psíquico | Especial | 100 | 100 | 10 |  |  |
| 541 | Plumerazo | Normal | Físico | 25 | 85 | 10 |  | MT84 |
| 542 | Vendaval | Volador | Especial | 110 | 70 | 10 |  | DT89 |
| 543 | Ariete | Normal | Físico | 120 | 100 | 15 |  |  |
| 544 | Rueda Doble | Acero | Físico | 50 | 85 | 15 |  |  |
| 545 | Bomba Ígnea | Fuego | Especial | 100 | 100 | 5 |  |  |
| 546 | Tecno Shock | Normal | Especial | 120 | 100 | 5 |  |  |
| 548 | Sable Místico | Lucha | Especial | 85 | 100 | 10 |  |  |
| 549 | Mundo Gélido | Hielo | Especial | 65 | 95 | 10 |  |  |
| 550 | Ataque Fulgor | Eléctrico | Físico | 130 | 85 | 5 |  |  |
| 551 | Llama Azul | Fuego | Especial | 130 | 85 | 5 |  |  |
| 552 | Danza Llama | Fuego | Especial | 80 | 100 | 10 |  |  |
| 553 | Rayo Gélido | Hielo | Físico | 140 | 90 | 5 |  |  |
| 554 | Llama Gélida | Hielo | Especial | 140 | 90 | 5 |  |  |
| 555 | Alarido | Siniestro | Especial | 55 | 95 | 15 |  | MT85 |
| 556 | Chuzos | Hielo | Físico | 85 | 90 | 10 |  |  |
| 557 | V de Fuego | Fuego | Físico | 180 | 95 | 5 |  |  |
| 558 | Llama Fusión | Fuego | Especial | 100 | 100 | 5 |  |  |
| 559 | Rayo Fusión | Eléctrico | Físico | 100 | 100 | 5 |  |  |
| 560 | Plancha Voladora | Lucha | Físico | 100 | 95 | 10 |  |  |
| 561 | Escudo Tatami | Lucha | Estado | — | — | 10 |  |  |
| 562 | Eructo | Veneno | Especial | 120 | 90 | 10 |  |  |
| 564 | Red Viscosa | Bicho | Estado | — | — | 20 |  |  |
| 565 | Aguijón Letal | Bicho | Físico | 50 | 100 | 25 |  |  |
| 566 | Golpe Fantasma | Fantasma | Físico | 90 | 100 | 10 |  | MT86 |
| 567 | Halloween | Fantasma | Estado | — | 100 | 20 |  |  |
| 568 | Rugido de Guerra | Normal | Estado | — | 100 | 30 |  |  |
| 570 | Carga Parábola | Eléctrico | Especial | 65 | 100 | 20 |  |  |
| 571 | Condena Silvana | Planta | Estado | — | 100 | 20 |  |  |
| 572 | Tormenta Floral | Planta | Físico | 90 | 100 | 15 |  |  |
| 573 | Liofilización | Hielo | Especial | 70 | 100 | 20 |  |  |
| 574 | Voz Cautivadora | Hada | Especial | 40 | — | 15 |  |  |
| 575 | Última Palabra | Siniestro | Estado | — | 100 | 20 |  |  |
| 576 | Reversión | Siniestro | Estado | — | — | 20 |  |  |
| 577 | Beso Drenaje | Hada | Especial | 50 | 100 | 10 |  | MT87 |
| 578 | Truco Defensa | Hada | Estado | — | — | 10 | 3 |  |
| 579 | Defensa Floral | Hada | Estado | — | — | 10 |  |  |
| 580 | Campo de Hierba | Planta | Estado | — | — | 10 |  | MT88 |
| 581 | Campo de Niebla | Hada | Estado | — | — | 10 |  | MT89 |
| 582 | Electrificación | Eléctrico | Estado | — | — | 20 |  |  |
| 583 | Carantoña | Hada | Físico | 90 | 90 | 10 |  | DT90 |
| 584 | Viento Feérico | Hada | Especial | 40 | 100 | 30 |  |  |
| 585 | Fuerza Lunar | Hada | Especial | 95 | 100 | 15 |  |  |
| 586 | Estruendo | Normal | Especial | 140 | 100 | 10 |  |  |
| 587 | Cerrojo Feérico | Hada | Estado | — | — | 10 |  |  |
| 588 | Escudo Real | Acero | Estado | — | — | 10 | 4 |  |
| 589 | Camaradería | Normal | Estado | — | — | 20 |  |  |
| 590 | Confidencia | Normal | Estado | — | — | 20 |  |  |
| 591 | Torm. Diamantes | Roca | Físico | 100 | 95 | 5 |  |  |
| 592 | Chorro de Vapor | Agua | Especial | 110 | 95 | 5 |  |  |
| 594 | Shuriken de Agua | Agua | Especial | 15 | 100 | 20 | 1 |  |
| 595 | Llama Embrujada | Fuego | Especial | 75 | 100 | 10 |  | MT92 |
| 596 | Barrera Espinosa | Planta | Estado | — | — | 10 | 4 |  |
| 597 | Niebla Aromática | Hada | Estado | — | — | 20 |  |  |
| 598 | Onda Anómala | Eléctrico | Estado | — | 100 | 15 |  | MT93 |
| 599 | Trampa Venenosa | Veneno | Estado | — | 100 | 20 |  | DT91 |
| 601 | Geocontrol | Hada | Estado | — | — | 10 |  |  |
| 602 | Aura Magnética | Eléctrico | Estado | — | — | 20 |  |  |
| 603 | Paga Extra | Normal | Estado | — | — | 30 |  |  |
| 604 | Campo Eléctrico | Eléctrico | Estado | — | — | 10 |  | MT90 |
| 605 | Brillo Mágico | Hada | Especial | 80 | 100 | 10 |  | DT92 |
| 606 | Celebración | Normal | Estado | — | — | 40 |  |  |
| 607 | Manos Juntas | Normal | Estado | — | — | 40 |  |  |
| 608 | Ojitos Tiernos | Hada | Estado | — | 100 | 30 | 1 |  |
| 609 | Moflete Estático | Eléctrico | Físico | 20 | 100 | 20 |  |  |
| 610 | Clemencia | Normal | Físico | 40 | 100 | 40 |  |  |
| 611 | Acoso | Bicho | Especial | 20 | 100 | 20 |  |  |
| 612 | Puño Incremento | Lucha | Físico | 40 | 100 | 20 |  |  |
| 613 | Ala Mortífera | Volador | Especial | 80 | 100 | 10 |  |  |
| 614 | Mil Flechas | Tierra | Físico | 90 | 100 | 10 |  |  |
| 615 | Mil Temblores | Tierra | Físico | 90 | 100 | 10 |  |  |
| 616 | Fuerza Telúrica | Tierra | Físico | 90 | 100 | 10 |  |  |
| 618 | Pulso Primigenio | Agua | Especial | 110 | 85 | 10 |  |  |
| 619 | Filo del Abismo | Tierra | Físico | 120 | 85 | 10 |  |  |
| 620 | Ascenso Draco | Volador | Físico | 120 | 100 | 5 |  |  |
| 659 | Recogearena | Tierra | Estado | — | — | 5 |  |  |
| 660 | Escaramuza | Bicho | Físico | 90 | 100 | 10 | 2 |  |
| 661 | Búnker | Veneno | Estado | — | — | 10 | 4 |  |
| 662 | Puntada Sombría | Fantasma | Físico | 80 | 100 | 10 |  |  |
| 663 | Lariat Oscuro | Siniestro | Físico | 85 | 100 | 10 |  | DT93 |
| 664 | Aria Burbuja | Agua | Especial | 90 | 100 | 10 |  |  |
| 666 | Cura Floral | Hada | Estado | — | — | 10 |  |  |
| 667 | Fuerza Equina | Tierra | Físico | 95 | 95 | 10 |  | DT94 |
| 668 | Absorbefuerza | Planta | Estado | — | 100 | 10 |  |  |
| 669 | Cuchilla Solar | Planta | Físico | 125 | 100 | 10 |  | MT12 |
| 670 | Follaje | Planta | Físico | 40 | 100 | 40 |  |  |
| 673 | Aguzar | Normal | Estado | — | — | 30 |  |  |
| 674 | Piñón Auxiliar | Acero | Estado | — | — | 20 |  |  |
| 675 | Golpe Mordaza | Siniestro | Físico | 80 | 100 | 15 |  | DT95 |
| 676 | Bola de Polen | Bicho | Especial | 90 | 100 | 15 |  | DT96 |
| 677 | Anclaje | Acero | Físico | 80 | 100 | 20 |  |  |
| 678 | Campo Psíquico | Psíquico | Estado | — | — | 10 |  | MT91 |
| 679 | Plancha | Bicho | Físico | 80 | 100 | 15 |  |  |
| 680 | Látigo Ígneo | Fuego | Físico | 80 | 100 | 15 |  |  |
| 681 | Chulería | Siniestro | Físico | 20 | 100 | 10 |  |  |
| 682 | Llama Final | Fuego | Especial | 130 | 100 | 5 |  |  |
| 683 | Cambiavelocidad | Psíquico | Estado | — | — | 10 |  | MT62 |
| 684 | Cuerno Certero | Acero | Físico | 70 | — | 10 |  | MT96 |
| 685 | Purificación | Veneno | Estado | — | — | 20 |  |  |
| 687 | Núcleo Castigo | Dragón | Especial | 100 | 100 | 10 |  |  |
| 688 | Patada Tropical | Planta | Físico | 70 | 100 | 15 |  |  |
| 689 | Mandato | Psíquico | Estado | — | — | 15 |  |  |
| 691 | Fragor Escamas | Dragón | Especial | 110 | 100 | 5 |  |  |
| 692 | Martillo Dragón | Dragón | Físico | 90 | 100 | 15 |  |  |
| 693 | Giro Vil | Siniestro | Físico | 60 | 100 | 20 |  | MT97 |
| 694 | Velo Aurora | Hielo | Estado | — | — | 20 |  |  |
| 704 | Coraza Trampa | Fuego | Especial | 150 | 100 | 5 | -3 |  |
| 705 | Cañón Floral | Hada | Especial | 130 | 90 | 5 |  |  |
| 706 | Psicocolmillo | Psíquico | Físico | 85 | 100 | 10 |  | DT97 |
| 707 | Pataleta | Tierra | Físico | 75 | 100 | 10 |  | MT98 |
| 708 | Hueso Sombrío | Fantasma | Físico | 85 | 100 | 10 |  |  |
| 709 | Roca Veloz | Roca | Físico | 40 | 100 | 20 | 1 |  |
| 710 | Hidroariete | Agua | Físico | 85 | 100 | 10 |  | DT98 |
| 711 | Láser Prisma | Psíquico | Especial | 160 | 100 | 10 |  |  |
| 712 | Robasombra | Fantasma | Físico | 90 | 100 | 10 |  |  |
| 713 | Meteoimpacto | Acero | Físico | 100 | 100 | 5 |  |  |
| 714 | Rayo Umbrío | Fantasma | Especial | 100 | 100 | 5 |  |  |
| 715 | Ojos Llorosos | Normal | Estado | — | — | 20 |  |  |
| 716 | Electropunzada | Eléctrico | Físico | 80 | 100 | 10 |  |  |
| 717 | Furia Natural | Hada | Especial | — | 90 | 10 |  |  |
| 718 | Multiataque | Normal | Físico | 120 | 100 | 10 |  |  |
| 720 | Cabeza Sorpresa | Fuego | Especial | 150 | 100 | 5 |  |  |
| 721 | Puños Plasma | Eléctrico | Físico | 100 | 100 | 15 |  |  |
| 722 | Géiser Fotónico | Psíquico | Especial | 100 | 100 | 5 |  |  |
| 742 | Ferropuño Doble | Acero | Físico | 60 | 100 | 5 |  |  |
| 743 | Maxibarrera | Normal | Estado | — | — | 10 | 4 |  |
| 744 | Cañón Dinamax | Dragón | Especial | 100 | 100 | 5 |  |  |
| 745 | Disparo Certero | Agua | Especial | 80 | 100 | 15 |  |  |
| 746 | Presa Maxilar | Siniestro | Físico | 80 | 100 | 10 |  |  |
| 747 | Atiborramiento | Normal | Estado | — | — | 10 |  |  |
| 748 | Bastión Final | Lucha | Estado | — | — | 5 |  |  |
| 749 | Alquitranazo | Roca | Estado | — | 100 | 15 |  |  |
| 750 | Polvo Mágico | Psíquico | Estado | — | 100 | 20 |  |  |
| 751 | Dracoflechas | Dragón | Físico | 50 | 100 | 10 |  |  |
| 752 | Hora del Té | Normal | Estado | — | — | 10 |  |  |
| 753 | Octopresa | Lucha | Estado | — | 100 | 15 |  |  |
| 754 | Electropico | Eléctrico | Físico | 85 | 100 | 10 |  |  |
| 755 | Branquibocado | Agua | Físico | 85 | 100 | 10 |  |  |
| 756 | Cambio de Cancha | Normal | Estado | — | 100 | 10 |  |  |
| 757 | Maxignición | Fuego | Físico | 100 | — | 10 |  |  |
| 758 | Maxinsecto | Bicho | Físico | 10 | — | 10 |  |  |
| 759 | Maxitormenta | Eléctrico | Físico | 10 | — | 10 |  |  |
| 760 | Maxiataque | Normal | Físico | 10 | — | 10 |  |  |
| 761 | Maxipuño | Lucha | Físico | 10 | — | 10 |  |  |
| 762 | Maxiespectro | Fantasma | Físico | 10 | — | 10 |  |  |
| 763 | Maxihelada | Hielo | Físico | 10 | — | 10 |  |  |
| 764 | Maxiácido | Veneno | Físico | 10 | — | 10 |  |  |
| 765 | Maxichorro | Agua | Físico | 10 | — | 10 |  |  |
| 766 | Maxiciclón | Volador | Físico | 10 | — | 10 |  |  |
| 767 | Maxiestela | Hada | Físico | 10 | — | 10 |  |  |
| 768 | Maxidraco | Dragón | Físico | 10 | — | 10 |  |  |
| 769 | Maxionda | Psíquico | Físico | 10 | — | 10 |  |  |
| 770 | Maxilito | Roca | Físico | 10 | — | 10 |  |  |
| 771 | Maxitemblor | Tierra | Físico | 10 | — | 10 |  |  |
| 772 | Maxisombra | Siniestro | Físico | 10 | — | 10 |  |  |
| 773 | Maxiflora | Planta | Físico | 10 | — | 10 |  |  |
| 774 | Maximetal | Acero | Físico | 10 | — | 10 |  |  |
| 775 | Estruendo Escama | Dragón | Estado | — | 100 | 5 |  |  |
| 776 | Plancha Corporal | Lucha | Físico | 80 | 100 | 10 |  | DT99 |
| 777 | Decoración | Hada | Estado | — | — | 15 |  |  |
| 778 | Batería Asalto | Planta | Físico | 80 | 100 | 10 |  |  |
| 779 | Cepo | Planta | Físico | 35 | 100 | 15 |  |  |
| 780 | Balón Ígneo | Fuego | Físico | 120 | 90 | 5 |  |  |
| 781 | Tajo Supremo | Acero | Físico | 100 | 100 | 5 |  |  |
| 782 | Embate Supremo | Acero | Físico | 100 | 100 | 5 |  |  |
| 783 | Rueda Aural | Eléctrico | Físico | 110 | 100 | 10 |  |  |
| 784 | Vasto Impacto | Dragón | Físico | 60 | 100 | 15 |  | MT99 |
| 785 | Punzada Rama | Planta | Físico | 40 | 100 | 40 |  |  |
| 786 | Amplificador | Eléctrico | Especial | 80 | 100 | 10 |  |  |
| 787 | Ácido Málico | Planta | Especial | 80 | 100 | 10 |  |  |
| 788 | Fuerza G | Planta | Físico | 80 | 100 | 10 |  |  |
| 789 | Choque Anímico | Hada | Físico | 75 | 100 | 15 |  |  |
| 790 | Cautivapor | Hada | Especial | 90 | 95 | 10 |  |  |
| 791 | Gota Vital | Agua | Estado | — | — | 10 |  |  |
| 792 | Obstrucción | Siniestro | Estado | — | 100 | 10 | 4 |  |
| 793 | Irreverencia | Siniestro | Físico | 80 | — | 10 |  |  |
| 794 | Asalto Estelar | Lucha | Físico | 150 | 100 | 5 |  |  |
| 795 | Rayo Infinito | Dragón | Especial | 160 | 90 | 5 |  |  |
| 796 | Metaláser | Acero | Especial | 140 | 95 | 5 |  |  |
| 797 | Vasta Fuerza | Psíquico | Especial | 80 | 100 | 10 |  |  |
| 798 | Allanador Férreo | Acero | Físico | 130 | 100 | 5 |  |  |
| 799 | Ráfaga Escamas | Dragón | Físico | 25 | 90 | 20 |  |  |
| 800 | Rayo Meteórico | Roca | Especial | 120 | 90 | 10 |  |  |
| 801 | Moluscañón | Veneno | Especial | 90 | 100 | 10 |  |  |
| 802 | Bruma Explosiva | Hada | Especial | 100 | 100 | 5 |  |  |
| 803 | Fitoimpulso | Planta | Físico | 55 | 100 | 20 |  |  |
| 804 | Alto Voltaje | Eléctrico | Especial | 70 | 100 | 20 |  |  |
| 805 | Pulso de Campo | Normal | Especial | 50 | 100 | 10 |  |  |
| 806 | Golpe Rastrero | Bicho | Físico | 70 | 90 | 10 |  |  |
| 807 | Envidia Ardiente | Fuego | Especial | 70 | 100 | 5 |  |  |
| 808 | Desahogo | Siniestro | Físico | 75 | 100 | 5 |  |  |
| 809 | Poltergeist | Fantasma | Físico | 110 | 90 | 5 |  |  |
| 810 | Gas Corrosivo | Veneno | Estado | — | 100 | 40 |  |  |
| 811 | Motivación | Lucha | Estado | — | — | 10 |  |  |
| 812 | Viraje | Agua | Físico | 60 | 100 | 20 |  |  |
| 813 | Triple Axel | Hielo | Físico | 20 | 90 | 10 |  |  |
| 814 | Ala Bis | Volador | Físico | 40 | 90 | 10 |  |  |
| 815 | Arenas Ardientes | Tierra | Especial | 70 | 100 | 10 |  |  |
| 816 | Cura Selvática | Planta | Estado | — | — | 10 |  |  |
| 817 | Golpe Oscuro | Siniestro | Físico | 75 | 100 | 5 |  |  |
| 818 | Azote Torrencial | Agua | Físico | 25 | 100 | 5 |  |  |
| 819 | Electrojaula | Eléctrico | Especial | 80 | 90 | 15 |  |  |
| 820 | Dracoenergía | Dragón | Especial | 150 | 100 | 5 |  |  |
| 821 | Mirada Heladora | Psíquico | Especial | 90 | 100 | 10 |  |  |
| 822 | Furia Candente | Siniestro | Especial | 90 | 100 | 10 |  |  |
| 823 | Patada Relámpago | Lucha | Físico | 90 | 100 | 10 |  |  |
| 824 | Lanza Glacial | Hielo | Físico | 120 | 100 | 5 |  |  |
| 825 | Orbes Espectro | Fantasma | Especial | 120 | 100 | 5 |  |  |
| 826 | Conjuro Funesto | Psíquico | Especial | 80 | 100 | 5 |  |  |

## 10. La partida (`main`) y los Pokémon en memoria: para el vial y para leer vidas y equipo

- La partida de Espada es un archivo `main` cifrado con SwishCrypto (XOR con una tabla fija + hash SHA-256 al final). Por dentro son **bloques con clave de 32 bits** (SCBlock). En Ryujinx está en `tools/ryujinx/publish/portable/bis/user/save/<id>/0/main`.
- **Equipo**: bloque `KParty` = **0x2985FE5D**: 6 Pokémon de 0x158 bytes (PK8 cifrado) y después el número de Pokémon.
- **Cajas**: `KBox` = **0x0D66012C**, 32 cajas de 30, 0x158 bytes cada uno.
- **Objetos**: `KItem` = **0x1177C2C4**: bolsillos de 4 bytes por objeto (u32: id en los 15 bits bajos, cantidad después; ver `InventoryPouch8.cs`).
- **Medallas y dinero**: `KMisc` = **0x1B882B09**: byte 0x00 = medallas (bits), u32 0x04 = dinero, u16 0x11C = PB.
- **Entrenador**: `KMyStatus` = **0xF25C070E** (nombre, ID, sexo, idioma).

### PK8: un Pokémon (0x148 guardado, 0x158 en el equipo)

| Offset | Campo |
|---|---|
| 0x00 | Clave de cifrado (u32) |
| 0x06 | Suma de comprobación (u16) |
| 0x08 | Especie (u16) |
| 0x0A | Objeto (u16) |
| 0x0C | ID/SID (u32) |
| 0x10 | Experiencia (u32) |
| 0x14 | Habilidad (u16) |
| 0x16 | Hueco de habilidad (bits 0-2), puede gigamax (bit 4) |
| 0x1C | PID (u32) |
| 0x20 | Naturaleza |
| 0x21 | Naturaleza de estadísticas (menta) |
| 0x22 | Sexo (bits 2-3) |
| 0x24 | Forma |
| 0x26-0x2B | EV (PS, At, Def, Vel, AtE, DefE) |
| 0x72-0x78 | Movimientos 1-4 (u16) |
| 0x7A-0x7D | PP 1-4 |
| 0x7E-0x81 | Más PP 1-4 |
| 0x8A | PS actuales (u16) |
| 0x8C | IV (u32, 5 bits cada uno) + huevo (bit 30) |
| 0x90 | Nivel dinamax |
| 0x94 | Estado alterado (u32) |
| 0x112 | Amistad |
| 0x148 | Nivel (solo equipo) |
| 0x14A | PS máximos (solo equipo) |
| 0x14C-0x154 | At, Def, Vel, AtE, DefE (solo equipo) |

El PK8 va cifrado igual que en Y (barajado de bloques de 0x50 con la clave de 0x00 y XOR con LCRNG): mismo algoritmo que PK6/PK7, con 4 bloques de 0x50. El vial de Y escribe PS y PP en memoria; en Espada habría que encontrar el equipo en la memoria de Ryujinx (buscar el bloque del equipo descifrado) o escribir la partida.

### Todos los bloques conocidos de la partida

| Bloque | Clave | Qué es |
|---|---|---|
| KTeamNames | 0x1920C1E4 | Team 1, 2...6 ((10 + terminator)*6 char16 strings) |
| KTeamIndexes | 0x33F39467 | Team Indexes for competition |
| KBoxLayout | 0x19722c89 | Box Names |
| KBoxWallpapers | 0x2EB1B190 | Box Wallpapers |
| KMenuButtons | 0xB1DDDCA8 | X Menu Button Order |
| KBox | 0x0d66012c | Box Data |
| KMysteryGift | 0x112d5141 | Mystery Gift Data |
| KItem | 0x1177c2c4 | Items |
| KCoordinates | 0x16aaa7fa | Coordinates? |
| KMisc | 0x1b882b09 | Money |
| KParty | 0x2985fe5d | Party Data |
| KDaycare | 0x2d6fba6a | Daycare slots (2 daycares) |
| KRecord | 0x37da95a3 |  |
| KZukan | 0x4716c404 | ZukanData_Pokemon |
| KZukanR1 | 0x3F936BA9 | ZukanData_PokemonR1 (Armor) |
| KZukanR2 | 0x3C9366F0 | ZukanData_PokemonR2 (Crown) |
| KPokedexRecommendation | 0xC3FB9E77 | Pokédex recommendations |
| KCurryDex | 0x6EB72940 | Curry Dex |
| KTrainerCard | 0x874da6fa | Trainer Card |
| KPlayTime | 0x8cbbfd90 | Time Played |
| KRaidSpawnList | 0x9033eb7b | Nest current values (hash, seed, meta) |
| KRaidSpawnListR1 | 0x158DA896 | Raid Data for DLC1 |
| KRaidSpawnListR2 | 0x148DA703 | Raid Data for DLC2 |
| KFused | 0xc0de5c5f | Fused PKM (*3) |
| KFusedCalyrex | 0xC37F267B | Fused Horse |
| KFashionUnlock | 0xd224f9ac | Fashion unlock bool array (owned for (each apparel type) * 0x80, then another array for "new") |
| KTitleScreenTeam | 0xE9BE28BF | Title Screen Team details |
| KEnteredHallOfFame | 0xE2F6E456 | U64 Unix Timestamp |
| KMyStatus | 0xf25c070e | Trainer Details |
| KFriendLeagueCards | 0x28e707f5 | League Cards received from other players |
| KNPCLeagueCards | 0xb1c26fb0 | League Cards received from NPCs |
| KNPCLeagueCardsR1 | 0xb868ee77 | League Cards received from NPCs on The Isle of Armor |
| KNPCLeagueCardsR2 | 0xB968F00A | League Cards received from NPCs on The Crown Tundra |
| KTrainer1EndlessRecordData | 0x79D787CB | Trainer 1's Data of Best Endless Dynamax Adventure Record |
| KTrainer2EndlessRecordData | 0x78D78638 | Trainer 2's Data of Best Endless Dynamax Adventure Record |
| KTrainer3EndlessRecordData | 0x7BD78AF1 | Trainer 3's Data of Best Endless Dynamax Adventure Record |
| KTrainer4EndlessRecordData | 0x7AD7895E | Trainer 4's Data of Best Endless Dynamax Adventure Record |
| KPokeJobStorage | 0xB25C772B | Pokémon storage while they are doing Jobs |
| KTeamLocks | 0x605EBC30 | Rental Teams - Objects (Blocks) |
| KRentalTeam1 | 0x149A1DD0 |  |
| KRentalTeam2 | 0x179A2289 |  |
| KRentalTeam3 | 0x169A20F6 |  |
| KRentalTeam4 | 0x199A25AF |  |
| KRentalTeam5 | 0x189A241C | private const uint KRentalTeamUnused = 0x159A1F63; // does not exist |
| KDownloadRules1 | 0xEEF1B186 |  |
| KDownloadRules2 | 0xEFF1B319 |  |
| KDownloadRules3 | 0xF0F1B4AC |  |
| KDownloadRules4 | 0xF1F1B63F |  |
| KDownloadRules5 | 0xF2F1B7D2 |  |
| KDownloadRules6 | 0xF3F1B965 | private const uint KDownloadRulesX = 0xF4F1BAF8; // does not exist |
| KDownloadRulesX | 0xF5F1BC8B | does not exist |
| KDownloadRulesX | 0xF6F1BE1E | does not exist |
| KDownloadRulesX | 0xF7F1BFB1 | does not exist |
| KDownloadRulesX | 0xF8F1C144 | does not exist |
| KDownloadRulesX | 0xF9F1C2D7 | does not exist |
| KDownloadRulesU1 | 0xFAF1C46A |  |
| KDownloadRulesU2 | 0xFBF1C5FD |  |
| KOfficialCompetition | 0xEEE5A3F8 | Raid DLC Flatbuffer Storage Objects (Blocks) |
| KDropRewards | 0x680EEB85 | drop_rewards |
| KDaiEncount | 0xAD3920F5 | dai_encount |
| KNormalEncount | 0xAD9DFA6A | normal_encount |
| KBonusRewards | 0xEFCAE04E | bonus_rewards |
| KNormalEncountRigel1 | 0x0E615A8C | normal_encount_rigel1 |
| KNormalEncountRigel2 | 0x11615F45 | normal_encount_rigel2 |
| KCapturedGalarianArticuno | 0x4CAB7DA6 | EF_R2_FURIIZAA_GET |
| KCapturedGalarianZapdos | 0x284CBECF | EF_R2_SANDAA_GET |
| KCapturedGalarianMoltres | 0xF1E493AA | EF_R2_FAIYAA_GET |
| KCapturedRegirock | 0xEE3F84E6 | FE_CAPTURE_REGIROCK |
| KCapturedRegice | 0xDAB3DD3A | FE_CAPTURE_REGIICE |
| KCapturedRegisteel | 0xEE1FD86E | FE_CAPTURE_REGISTEEL |
| KCapturedSpiritomb | 0x11C12005 | FE_CAPTURE_MIKARUGE |
| KCapturedRegigigas | 0xC4308A93 | FE_CAPTURE_REGIGIGASU |
| KDisappearedCobalion | 0xBB305227 | z_wr0312_SymbolEncountPokemonGimmickSpawner_WR03_Sanjyuusi |
| KDisappearedTerrakion | 0x750C83A4 | z_wr0322_SymbolEncountPokemonGimmickSpawner_WR03_Sanjyuusi |
| KDisappearedVirizion | 0x1A27DF2C | z_wr0304_SymbolEncountPokemonGimmickSpawner_WR03_Sanjyuusi |
| KDisappearedKeldeo | 0xA097DE31 | z_wr0321_SymbolEncountPokemonGimmickSpawner_WR03_Sanjyuusi |
| KCapturedRegieleki | 0x4F4AEC32 | FE_CAPTURE_REDEN |
| KCapturedRegidrago | 0x4F30F174 | FE_CAPTURE_REDRA |
| KCapturedArticuno | 0xF75E52CF |  |
| KCapturedZapdos | 0xF75E5635 |  |
| KCapturedMoltres | 0xF75E511C |  |
| KCapturedMewtwo | 0xF75E4DB6 |  |
| KCapturedRaikou | 0xF75E4C03 |  |
| KCapturedEntei | 0xF75E4A50 |  |
| KCapturedSuicune | 0xF75E4F69 |  |
| KCapturedLugia | 0xF75E621A |  |
| KCapturedHoOh | 0xF75E63CD |  |
| KCapturedLatias | 0xF760948B |  |
| KCapturedLatios | 0xF76092D8 |  |
| KCapturedKyogre | 0xF760963E |  |
| KCapturedGroudon | 0xF76097F1 |  |
| KCapturedRayquaza | 0xF7609B57 |  |
| KCapturedUxie | 0xF76099A4 |  |
| KCapturedMesprit | 0xF7609D0A |  |
| KCapturedAzelf | 0xF7609EBD |  |
| KCapturedDialga | 0xF76086F3 |  |
| KCapturedPalkia | 0xF7608540 |  |
| KCapturedHeatran | 0xF7582323 |  |
| KCapturedGiratina | 0xF7582170 |  |
| KCapturedCresselia | 0xF75824D6 |  |
| KCapturedTornadus | 0xF7582689 |  |
| KCapturedThundurus | 0xF758283C |  |
| KCapturedReshiram | 0xF7582BA2 |  |
| KCapturedZekrom | 0xF7582D55 |  |
| KCapturedLandorus | 0xF75829EF |  |
| KCapturedKyurem | 0xF7582F08 |  |
| KCapturedXerneas | 0xF75830BB |  |
| KCapturedYveltal | 0xF75B3AF9 |  |
| KCapturedZygarde | 0xF75B3946 |  |
| KCapturedTapuKoko | 0xF75B3793 |  |
| KCapturedTapuLele | 0xF75B35E0 |  |
| KCapturedTapuBulu | 0xF75B41C5 |  |
| KCapturedTapuFini | 0xF75B4012 |  |
| KCapturedSolgaleo | 0xF75B3E5F |  |
| KCapturedLunala | 0xF75B3CAC |  |
| KCapturedNihilego | 0xF75B46DE |  |
| KCapturedBuzzwole | 0xF769AAC6 |  |
| KCapturedPheromosa | 0xF769AC79 |  |
| KCapturedXurkitree | 0xF769A760 |  |
| KCapturedCelesteela | 0xF769B192 |  |
| KCapturedKartana | 0xF769A913 |  |
| KCapturedGuzzlord | 0xF769B345 |  |
| KCapturedNecrozma | 0xF75B4891 |  |
| KCapturedStakataka | 0xF769B85E |  |
| KCapturedBlacephalon | 0xF769AFDF | Gift event flags (bool) |
| KReceivedGiftChoiceBulbasaur | 0x4F240749 |  |
| KReceivedGiftCharmander | 0x178159E5 |  |
| KReceivedGiftChoiceSquirtle | 0x08F829F8 |  |
| KReceivedGiftPikachu | 0x9D95E9CA |  |
| KReceivedGiftEevee | 0x855235FF |  |
| KReceivedGiftTypeNull | 0x2AB6CECC |  |
| KReceivedGiftCosmog | 0x52F6F77F |  |
| KReceivedGiftPoipole | 0x4B3C9063 |  |
| KReceivedGiftToxel | 0xC41B40F7 | General purpose event flags (bool) |
| KSecretBoxUnlocked | 0x32A339E9 | FSYS_SECRET_BOX |
| KUnlockedYComm | 0xDE0EEF6F | FSYS_LIVE_COMM_OPEN |
| KUnlockedJudge | 0xD0E267EB | FSYS_JUDGE_OPEN |
| KUnlockedWaterModeBike | 0x7526A53C | FSYS_FLAG_NAMINORI_OPEN |
| KUnlockedUBsInMaxLair | 0xB99A1E28 | FSYS_CHIKA_UB_OPEN |
| KPlayRecordsPikachu | 0x1C74460E | FSYS_PLAY_LETSGO_PIKACHU |
| KPlayRecordsEevee | 0xC804E4AF | FSYS_PLAY_LETSGO_EEVEE |
| KPlayRecordsQuest | 0xBF24DDAE | FSYS_PLAY_POKEMON_QUEST |
| KDojoHairStylistAvailable | 0xE02A722C |  |
| KDojoBrokenRotomiDisappeared | 0x60E04225 |  |
| KDojoRotomiDisappeared | 0x82E071A0 |  |
| KDojoTableDisappeared | 0x3D83DC85 |  |
| KDojoDrinksVendingMachineDisappeared | 0x209CF1DC |  |
| KDojoVitaminsVendingMachineDisappeared | 0x5C3ED669 |  |
| KCanBattleHoney | 0xC0423F6D |  |
| KBattledHoneyToday | 0xDDA3F583 | Values |
| KCurrentBox | 0x017C3CBB | U32 Box Index |
| KBoxesUnlocked | 0x71825204 | U32 |
| KGameLanguage | 0x0BFDEBA1 | U32 Game Language |
| KRepel | 0x9ec079da | U16 Repel Steps remaining |
| KRotoRally | 0x38548020 | U32 Roto Rally Score (99,999 cap) |
| KBattleTowerSinglesVictory | 0x436CAF2B | U32 Singles victories (9,999,999 cap) |
| KBattleTowerDoublesVictory | 0x0D477836 | U32 Doubles victories (9,999,999 cap) |
| KBattleTowerSinglesStreak | 0x6226F5AD | U16 Singles Streak (300 cap) |
| KBattleTowerDoublesStreak | 0x5F74FCEE | U16 Doubles Streak (300 cap) |
| KStarterChoice | 0x3677602D | U32 Grookey=0, Scorbunny=1, Sobble=2 |
| KDiggingDuoStreakSkill | 0xA0F49CFB | U32 |
| KDiggingDuoStreakStamina | 0x066F38F5 | U32 |
| KBirthMonth | 0x0D987D50 | U32 |
| KBirthDay | 0x355C8314 | U32 |
| KCurrentDexEntry | 0x62743428 | U16 Species ID of last Pokédex entry viewed in Galar Dex |
| KCurrentDexEntryR1 | 0x789FF72D | U16 Species ID of last Pokédex entry viewed in Armor Dex |
| KCurrentDexEntryR2 | 0x759FF274 | U16 Species ID of last Pokédex entry viewed in Crown Dex |
| KCurrentDex | 0x9CF58395 | U32 Galar=0, Armor=1, Crown=2 |
| KVolumeBackgroundMusic | 0xF8154AC9 | U32 0-10 |
| KVolumeSoundEffects | 0x62F05895 | U32 0-10 |
| KVolumePokemonCries | 0x1D482A63 | U32 0-10 |
| KRecordCramorantRobo | 0xB9C0ECFC | cormorant_robo (Cram-o-matic uses) |
| KRecordBattleVersion | 0x7A9EF7D9 | battle_rom_mark (Past-gen Pokémon reset for battling in Ranked) |
| KRecordSparringTypesCleared | 0xBB1DE8EF | Number of Types cleared in Restricted Sparring |
| KOptionTextSpeed | 0x92EB0306 | U32 TextSpeedOption |
| KOptionBattleEffects | 0xCCC153CD | U32 OptOut (Show effects by default) |
| KOptionBattleStyle | 0x765468C3 | U32 OptOut (Allow Switch by default) |
| KOptionSendToBoxes | 0xB1C7C436 | U32 OptIn |
| KOptionGiveNicknames | 0x26A1BEDE | U32 OptOut |
| KOptionUseGyroscope | 0x79C56A5C | U32 OptOut |
| KOptionCameraVertical | 0x2846B7DB | U32 OptOut Invert=1 |
| KOptionCameraHorizontal | 0x7D249649 | U32 OptOut Invert=1 |
| KOptionCasualControls | 0x3B23B1E2 | U32 OptOut Casual=0 |
| KOptionAutoSave | 0xB027F396 | U32 OptOut AutoSave=0 |
| KOptionShowNicknames | 0xCA8A8CEE | U32 OptOut Show=0 |
| KOptionShowMoves | 0x9C781AE2 | U32 OptOut Show=0 |
| KDiggingPaWattStreak | 0x68BBA8B1 | U32 Most Watts dug up by the Digging Pa |
| KAlolanDiglettFound | 0x4AEA5A7E | U32 Amount of Alolan Diglett found on Isle of Armor |
| KBikeBoostChargeSteps | 0x57F29628 | U32 Current step counter, fully charged when this value matches KBikeBoostChargeLimit |
| KBikeBoostChargeLimit | 0xF64719D9 | U32 Steps to charge bike boost, starts at 128 -> 64 when fully upgraded |
| KEggHatchCycleSteps | 0x6C99F9A0 | U16 Current step counter for an egg cycle, 0-127 |
| KFriendshipWalkSteps | 0xE2798DDE | U8 Current step counter for party to gain friendship, 0-127 |
| KDojoWattDonationProgress | 0x0CBEB855 | U32 Progress of Watt Donations 0-15; 15=Completed |
| KDojoWattDonationTotal | 0xC7161487 | U32 Amount of Watts donated to Master Dojo |
| KStorySoniaCTQuestStatus | 0x4DBB9B79 | U32 Swords of Justice Quest status. Values are 0=Can't Start, 10=Can Start, 20=Camera Highlights Cobalion Footprints, 30=In Progress |
| KStorySoniaCTQuestProgress | 0xCB135C68 | U32 Swords of Justice Quest progress. Values are from 0=0 Reported, 1=1 Reported, 2=2 Reported, 4=3 Reported, 7=Keldeo Caught, 8=Keldeo Reported; 8=Completed |
| KStorySoniaCTQuestCobalionProgress | 0xC35F6291 | U32 Sword of Justice Cobalion progress. Values are 0=Footprints Unreported, 1=Location Revealed, 2=Caught, 3=Capture Reported |
| KStorySoniaCTQuestTerrakionProgress | 0x03C69A96 | U32 Sword of Justice Terrakion progress. Values are 0=Footprints Unreported, 1=Location Revealed, 2=Caught, 3=Capture Reported |
| KStorySoniaCTQuestVirizionProgress | 0xB98F962B | U32 Sword of Justice Virizion progress. Values are 0=Footprints Unreported, 1=Location Revealed, 2=Caught, 3=Capture Reported |
| KStorySoniaCTQuestKeldeoProgress | 0x9A39C8FC | U32 Sword of Justice Keldeo progress. Values are 0=Have To Camp, 2=Appeared, 3=Caught |
| KSparringStreakNormal | 0xDB5E16CB | U32 Best Normal-Type Restricted Sparring Streak |
| KSparringNormalPartySlot1Species | 0x7BF09DD3 | U16 Species ID of 1st PKM used in party |
| KSparringNormalPartySlot2Species | 0x7AF09C40 | U16 Species ID of 2nd PKM used in party |
| KSparringNormalPartySlot3Species | 0x7DF0A0F9 | U16 Species ID of 3rd PKM used in party |
| KSparringNormalPartySlot1Gender | 0xF8FB2876 | U32 Gender ID of 1st PKM used in party |
| KSparringNormalPartySlot2Gender | 0xF9FB2A09 | U32 Gender ID of 2nd PKM used in party |
| KSparringNormalPartySlot3Gender | 0xF6FB2550 | U32 Gender ID of 3rd PKM used in party |
| KSparringNormalPartySlot1Form | 0xE5181ED2 | U32 Form ID of 1st PKM used in party |
| KSparringNormalPartySlot2Form | 0xE6182065 | U32 Form ID of 2nd PKM used in party |
| KSparringNormalPartySlot3Form | 0xE3181BAC | U32 Form ID of 3rd PKM used in party |
| KSparringNormalPartySlot1EC | 0xE95199D1 | U32 Encryption Constant of 1st PKM used in party |
| KSparringNormalPartySlot2EC | 0xE851983E | U32 Encryption Constant of 2nd PKM used in party |
| KSparringNormalPartySlot3EC | 0xE75196AB | U32 Encryption Constant of 3rd PKM used in party |
| KSparringStreakFire | 0xD25E08A0 | U32 Best Fire-Type Restricted Sparring Streak |
| KSparringFirePartySlot1Species | 0x455C523A | U16 Species ID of 1st PKM used in party |
| KSparringFirePartySlot2Species | 0x465C53CD | U16 Species ID of 2nd PKM used in party |
| KSparringFirePartySlot3Species | 0x435C4F14 | U16 Species ID of 3rd PKM used in party |
| KSparringFirePartySlot1Gender | 0x4E5271EF | U32 Gender ID of 1st PKM used in party |
| KSparringFirePartySlot2Gender | 0x4D52705C | U32 Gender ID of 2nd PKM used in party |
| KSparringFirePartySlot3Gender | 0x50527515 | U32 Gender ID of 3rd PKM used in party |
| KSparringFirePartySlot1Form | 0x41E9A3FB | U32 Form ID of 1st PKM used in party |
| KSparringFirePartySlot2Form | 0x40E9A268 | U32 Form ID of 2nd PKM used in party |
| KSparringFirePartySlot3Form | 0x43E9A721 | U32 Form ID of 3rd PKM used in party |
| KSparringFirePartySlot1EC | 0x1F637658 | U32 Encryption Constant of 1st PKM used in party |
| KSparringFirePartySlot2EC | 0x206377EB | U32 Encryption Constant of 2nd PKM used in party |
| KSparringFirePartySlot3EC | 0x2163797E | U32 Encryption Constant of 3rd PKM used in party |
| KSparringStreakWater | 0xD55BCEC2 | U32 Best Water-Type Restricted Sparring Streak |
| KSparringWaterPartySlot1Species | 0x30396510 | U16 Species ID of 1st PKM used in party |
| KSparringWaterPartySlot2Species | 0x313966A3 | U16 Species ID of 2nd PKM used in party |
| KSparringWaterPartySlot3Species | 0x32396836 | U16 Species ID of 3rd PKM used in party |
| KSparringWaterPartySlot1Gender | 0xC3264459 | U32 Gender ID of 1st PKM used in party |
| KSparringWaterPartySlot2Gender | 0xC22642C6 | U32 Gender ID of 2nd PKM used in party |
| KSparringWaterPartySlot3Gender | 0xC1264133 | U32 Gender ID of 3rd PKM used in party |
| KSparringWaterPartySlot1Form | 0x9AB09895 | U32 Form ID of 1st PKM used in party |
| KSparringWaterPartySlot2Form | 0x99B09702 | U32 Form ID of 2nd PKM used in party |
| KSparringWaterPartySlot3Form | 0x98B0956F | U32 Form ID of 3rd PKM used in party |
| KSparringWaterPartySlot1EC | 0x1DE9496E | U32 Encryption Constant of 1st PKM used in party |
| KSparringWaterPartySlot2EC | 0x1EE94B01 | U32 Encryption Constant of 2nd PKM used in party |
| KSparringWaterPartySlot3EC | 0x1BE94648 | U32 Encryption Constant of 3rd PKM used in party |
| KSparringStreakElectric | 0xD35BCB9C | U32 Best Electric-Type Restricted Sparring Streak |
| KSparringElectricPartySlot1Species | 0x1E5FB12E | U16 Species ID of 1st PKM used in party |
| KSparringElectricPartySlot2Species | 0x1F5FB2C1 | U16 Species ID of 2nd PKM used in party |
| KSparringElectricPartySlot3Species | 0x1C5FAE08 | U16 Species ID of 3rd PKM used in party |
| KSparringElectricPartySlot1Gender | 0x3DF2EAF7 | U32 Gender ID of 1st PKM used in party |
| KSparringElectricPartySlot2Gender | 0x3CF2E964 | U32 Gender ID of 2nd PKM used in party |
| KSparringElectricPartySlot3Gender | 0x3FF2EE1D | U32 Gender ID of 3rd PKM used in party |
| KSparringElectricPartySlot1Form | 0xE74A9573 | U32 Form ID of 1st PKM used in party |
| KSparringElectricPartySlot2Form | 0xE64A93E0 | U32 Form ID of 2nd PKM used in party |
| KSparringElectricPartySlot3Form | 0xE94A9899 | U32 Form ID of 3rd PKM used in party |
| KSparringElectricPartySlot1EC | 0x2FC2FD50 | U32 Encryption Constant of 1st PKM used in party |
| KSparringElectricPartySlot2EC | 0x30C2FEE3 | U32 Encryption Constant of 2nd PKM used in party |
| KSparringElectricPartySlot3EC | 0x31C30076 | U32 Encryption Constant of 3rd PKM used in party |
| KSparringStreakGrass | 0xD65BD055 | U32 Best Grass-Type Restricted Sparring Streak |
| KSparringGrassPartySlot1Species | 0x70973021 | U16 Species ID of 1st PKM used in party |
| KSparringGrassPartySlot2Species | 0x6F972E8E | U16 Species ID of 2nd PKM used in party |
| KSparringGrassPartySlot3Species | 0x6E972CFB | U16 Species ID of 3rd PKM used in party |
| KSparringGrassPartySlot1Gender | 0x2454C888 | U32 Gender ID of 1st PKM used in party |
| KSparringGrassPartySlot2Gender | 0x2554CA1B | U32 Gender ID of 2nd PKM used in party |
| KSparringGrassPartySlot3Gender | 0x2654CBAE | U32 Gender ID of 3rd PKM used in party |
| KSparringGrassPartySlot1Form | 0xB3FF0924 | U32 Form ID of 1st PKM used in party |
| KSparringGrassPartySlot2Form | 0xB4FF0AB7 | U32 Form ID of 2nd PKM used in party |
| KSparringGrassPartySlot3Form | 0xB5FF0C4A | U32 Form ID of 3rd PKM used in party |
| KSparringGrassPartySlot1EC | 0x044B26FF | U32 Encryption Constant of 1st PKM used in party |
| KSparringGrassPartySlot2EC | 0x034B256C | U32 Encryption Constant of 2nd PKM used in party |
| KSparringGrassPartySlot3EC | 0x064B2A25 | U32 Encryption Constant of 3rd PKM used in party |
| KSparringStreakIce | 0xD15BC876 | U32 Best Ice-Type Restricted Sparring Streak |
| KSparringIcePartySlot1Species | 0x892112D4 | U16 Species ID of 1st PKM used in party |
| KSparringIcePartySlot2Species | 0x8A211467 | U16 Species ID of 2nd PKM used in party |
| KSparringIcePartySlot3Species | 0x8B2115FA | U16 Species ID of 3rd PKM used in party |
| KSparringIcePartySlot1Gender | 0x355AA71D | U32 Gender ID of 1st PKM used in party |
| KSparringIcePartySlot2Gender | 0x345AA58A | U32 Gender ID of 2nd PKM used in party |
| KSparringIcePartySlot3Gender | 0x335AA3F7 | U32 Gender ID of 3rd PKM used in party |
| KSparringIcePartySlot1Form | 0xE1C853B1 | U32 Form ID of 1st PKM used in party |
| KSparringIcePartySlot2Form | 0xE0C8521E | U32 Form ID of 2nd PKM used in party |
| KSparringIcePartySlot3Form | 0xDFC8508B | U32 Form ID of 3rd PKM used in party |
| KSparringIcePartySlot1EC | 0xEFCE9172 | U32 Encryption Constant of 1st PKM used in party |
| KSparringIcePartySlot2EC | 0xF0CE9305 | U32 Encryption Constant of 2nd PKM used in party |
| KSparringIcePartySlot3EC | 0xEDCE8E4C | U32 Encryption Constant of 3rd PKM used in party |
| KSparringStreakFighting | 0xDA5E1538 | U32 Best Fighting-Type Restricted Sparring Streak |
| KSparringFightingPartySlot1Species | 0x153FD7E2 | U16 Species ID of 1st PKM used in party |
| KSparringFightingPartySlot2Species | 0x163FD975 | U16 Species ID of 2nd PKM used in party |
| KSparringFightingPartySlot3Species | 0x133FD4BC | U16 Species ID of 3rd PKM used in party |
| KSparringFightingPartySlot1Gender | 0x7E6EEC47 | U32 Gender ID of 1st PKM used in party |
| KSparringFightingPartySlot2Gender | 0x7D6EEAB4 | U32 Gender ID of 2nd PKM used in party |
| KSparringFightingPartySlot3Gender | 0x806EEF6D | U32 Gender ID of 3rd PKM used in party |
| KSparringFightingPartySlot1Form | 0x1EC26C83 | U32 Form ID of 1st PKM used in party |
| KSparringFightingPartySlot2Form | 0x1DC26AF0 | U32 Form ID of 2nd PKM used in party |
| KSparringFightingPartySlot3Form | 0x20C26FA9 | U32 Form ID of 3rd PKM used in party |
| KSparringFightingPartySlot1EC | 0x62A0A180 | U32 Encryption Constant of 1st PKM used in party |
| KSparringFightingPartySlot2EC | 0x63A0A313 | U32 Encryption Constant of 2nd PKM used in party |
| KSparringFightingPartySlot3EC | 0x64A0A4A6 | U32 Encryption Constant of 3rd PKM used in party |
| KSparringStreakPoison | 0xDC5E185E | U32 Best Poison-Type Restricted Sparring Streak |
| KSparringPoisonPartySlot1Species | 0x3BFF8084 | U16 Species ID of 1st PKM used in party |
| KSparringPoisonPartySlot2Species | 0x3CFF8217 | U16 Species ID of 2nd PKM used in party |
| KSparringPoisonPartySlot3Species | 0x3DFF83AA | U16 Species ID of 3rd PKM used in party |
| KSparringPoisonPartySlot1Gender | 0x11850B29 | U32 Gender ID of 1st PKM used in party |
| KSparringPoisonPartySlot2Gender | 0x10850996 | U32 Gender ID of 2nd PKM used in party |
| KSparringPoisonPartySlot3Gender | 0x0F850803 | U32 Gender ID of 3rd PKM used in party |
| KSparringPoisonPartySlot1Form | 0xD0EB3B25 | U32 Form ID of 1st PKM used in party |
| KSparringPoisonPartySlot2Form | 0xCFEB3992 | U32 Form ID of 2nd PKM used in party |
| KSparringPoisonPartySlot3Form | 0xCEEB37FF | U32 Form ID of 3rd PKM used in party |
| KSparringPoisonPartySlot1EC | 0x171AE45E | U32 Encryption Constant of 1st PKM used in party |
| KSparringPoisonPartySlot2EC | 0x181AE5F1 | U32 Encryption Constant of 2nd PKM used in party |
| KSparringPoisonPartySlot3EC | 0x151AE138 | U32 Encryption Constant of 3rd PKM used in party |
| KSparringStreakGround | 0xDF5E1D17 | U32 Best Ground-Type Restricted Sparring Streak |
| KSparringGroundPartySlot1Species | 0x29BC6D6F | U16 Species ID of 1st PKM used in party |
| KSparringGroundPartySlot2Species | 0x28BC6BDC | U16 Species ID of 2nd PKM used in party |
| KSparringGroundPartySlot3Species | 0x2BBC7095 | U16 Species ID of 3rd PKM used in party |
| KSparringGroundPartySlot1Gender | 0x69F256BA | U32 Gender ID of 1st PKM used in party |
| KSparringGroundPartySlot2Gender | 0x6AF2584D | U32 Gender ID of 2nd PKM used in party |
| KSparringGroundPartySlot3Gender | 0x67F25394 | U32 Gender ID of 3rd PKM used in party |
| KSparringGroundPartySlot1Form | 0x2C7F8BCE | U32 Form ID of 1st PKM used in party |
| KSparringGroundPartySlot2Form | 0x2D7F8D61 | U32 Form ID of 2nd PKM used in party |
| KSparringGroundPartySlot3Form | 0x2A7F88A8 | U32 Form ID of 3rd PKM used in party |
| KSparringGroundPartySlot1EC | 0xBA495F35 | U32 Encryption Constant of 1st PKM used in party |
| KSparringGroundPartySlot2EC | 0xB9495DA2 | U32 Encryption Constant of 2nd PKM used in party |
| KSparringGroundPartySlot3EC | 0xB8495C0F | U32 Encryption Constant of 3rd PKM used in party |
| KSparringStreakFlying | 0xDD5E19F1 | U32 Best Flying-Type Restricted Sparring Streak |
| KSparringFlyingPartySlot1Species | 0xA17311F5 | U16 Species ID of 1st PKM used in party |
| KSparringFlyingPartySlot2Species | 0xA0731062 | U16 Species ID of 2nd PKM used in party |
| KSparringFlyingPartySlot3Species | 0x9F730ECF | U16 Species ID of 3rd PKM used in party |
| KSparringFlyingPartySlot1Gender | 0x2B232D98 | U32 Gender ID of 1st PKM used in party |
| KSparringFlyingPartySlot2Gender | 0x2C232F2B | U32 Gender ID of 2nd PKM used in party |
| KSparringFlyingPartySlot3Gender | 0x2D2330BE | U32 Gender ID of 3rd PKM used in party |
| KSparringFlyingPartySlot1Form | 0x23E747F4 | U32 Form ID of 1st PKM used in party |
| KSparringFlyingPartySlot2Form | 0x24E74987 | U32 Form ID of 2nd PKM used in party |
| KSparringFlyingPartySlot3Form | 0x25E74B1A | U32 Form ID of 3rd PKM used in party |
| KSparringFlyingPartySlot1EC | 0x4292BAAF | U32 Encryption Constant of 1st PKM used in party |
| KSparringFlyingPartySlot2EC | 0x4192B91C | U32 Encryption Constant of 2nd PKM used in party |
| KSparringFlyingPartySlot3EC | 0x4492BDD5 | U32 Encryption Constant of 3rd PKM used in party |
| KSparringStreakPsychic | 0xD45BCD2F | U32 Best Psychic-Type Restricted Sparring Streak |
| KSparringPsychicPartySlot1Species | 0x04C18EBF | U16 Species ID of 1st PKM used in party |
| KSparringPsychicPartySlot2Species | 0x03C18D2C | U16 Species ID of 2nd PKM used in party |
| KSparringPsychicPartySlot3Species | 0x06C191E5 | U16 Species ID of 3rd PKM used in party |
| KSparringPsychicPartySlot1Gender | 0x70EEC566 | U32 Gender ID of 1st PKM used in party |
| KSparringPsychicPartySlot2Gender | 0x71EEC6F9 | U32 Gender ID of 2nd PKM used in party |
| KSparringPsychicPartySlot3Gender | 0x6EEEC240 | U32 Gender ID of 3rd PKM used in party |
| KSparringPsychicPartySlot1Form | 0x81D70402 | U32 Form ID of 1st PKM used in party |
| KSparringPsychicPartySlot2Form | 0x82D70595 | U32 Form ID of 2nd PKM used in party |
| KSparringPsychicPartySlot3Form | 0x7FD700DC | U32 Form ID of 3rd PKM used in party |
| KSparringPsychicPartySlot1EC | 0x896D7D61 | U32 Encryption Constant of 1st PKM used in party |
| KSparringPsychicPartySlot2EC | 0x886D7BCE | U32 Encryption Constant of 2nd PKM used in party |
| KSparringPsychicPartySlot3EC | 0x876D7A3B | U32 Encryption Constant of 3rd PKM used in party |
| KSparringStreakBug | 0xE15E203D | U32 Best Bug-Type Restricted Sparring Streak |
| KSparringBugPartySlot1Species | 0xE9C80191 | U16 Species ID of 1st PKM used in party |
| KSparringBugPartySlot2Species | 0xE8C7FFFE | U16 Species ID of 2nd PKM used in party |
| KSparringBugPartySlot3Species | 0xE7C7FE6B | U16 Species ID of 3rd PKM used in party |
| KSparringBugPartySlot1Gender | 0xFC1AF2FC | U32 Gender ID of 1st PKM used in party |
| KSparringBugPartySlot2Gender | 0xFD1AF48F | U32 Gender ID of 2nd PKM used in party |
| KSparringBugPartySlot3Gender | 0xFE1AF622 | U32 Gender ID of 3rd PKM used in party |
| KSparringBugPartySlot1Form | 0x32EF5030 | U32 Form ID of 1st PKM used in party |
| KSparringBugPartySlot2Form | 0x33EF51C3 | U32 Form ID of 2nd PKM used in party |
| KSparringBugPartySlot3Form | 0x34EF5356 | U32 Form ID of 3rd PKM used in party |
| KSparringBugPartySlot1EC | 0x7B7A3613 | U32 Encryption Constant of 1st PKM used in party |
| KSparringBugPartySlot2EC | 0x7A7A3480 | U32 Encryption Constant of 2nd PKM used in party |
| KSparringBugPartySlot3EC | 0x7D7A3939 | U32 Encryption Constant of 3rd PKM used in party |
| KSparringStreakRock | 0xDE5E1B84 | U32 Best Rock-Type Restricted Sparring Streak |
| KSparringRockPartySlot1Species | 0xFE44971E | U16 Species ID of 1st PKM used in party |
| KSparringRockPartySlot2Species | 0xFF4498B1 | U16 Species ID of 2nd PKM used in party |
| KSparringRockPartySlot3Species | 0xFC4493F8 | U16 Species ID of 3rd PKM used in party |
| KSparringRockPartySlot1Gender | 0x96A7618B | U32 Gender ID of 1st PKM used in party |
| KSparringRockPartySlot2Gender | 0x95A75FF8 | U32 Gender ID of 2nd PKM used in party |
| KSparringRockPartySlot3Gender | 0x98A764B1 | U32 Gender ID of 3rd PKM used in party |
| KSparringRockPartySlot1Form | 0x92E09FDF | U32 Form ID of 1st PKM used in party |
| KSparringRockPartySlot2Form | 0x91E09E4C | U32 Form ID of 2nd PKM used in party |
| KSparringRockPartySlot3Form | 0x94E0A305 | U32 Form ID of 3rd PKM used in party |
| KSparringRockPartySlot1EC | 0x54D5CDC4 | U32 Encryption Constant of 1st PKM used in party |
| KSparringRockPartySlot2EC | 0x55D5CF57 | U32 Encryption Constant of 2nd PKM used in party |
| KSparringRockPartySlot3EC | 0x56D5D0EA | U32 Encryption Constant of 3rd PKM used in party |
| KSparringStreakGhost | 0xE05E1EAA | U32 Best Ghost-Type Restricted Sparring Streak |
| KSparringGhostPartySlot1Species | 0x63170940 | U16 Species ID of 1st PKM used in party |
| KSparringGhostPartySlot2Species | 0x64170AD3 | U16 Species ID of 2nd PKM used in party |
| KSparringGhostPartySlot3Species | 0x65170C66 | U16 Species ID of 3rd PKM used in party |
| KSparringGhostPartySlot1Gender | 0xBC29D5AD | U32 Gender ID of 1st PKM used in party |
| KSparringGhostPartySlot2Gender | 0xBB29D41A | U32 Gender ID of 2nd PKM used in party |
| KSparringGhostPartySlot3Gender | 0xBA29D287 | U32 Gender ID of 3rd PKM used in party |
| KSparringGhostPartySlot1Form | 0xFEB64141 | U32 Form ID of 1st PKM used in party |
| KSparringGhostPartySlot2Form | 0xFDB63FAE | U32 Form ID of 2nd PKM used in party |
| KSparringGhostPartySlot3Form | 0xFCB63E1B | U32 Form ID of 3rd PKM used in party |
| KSparringGhostPartySlot1EC | 0x14C97022 | U32 Encryption Constant of 1st PKM used in party |
| KSparringGhostPartySlot2EC | 0x15C971B5 | U32 Encryption Constant of 2nd PKM used in party |
| KSparringGhostPartySlot3EC | 0x12C96CFC | U32 Encryption Constant of 3rd PKM used in party |
| KSparringStreakDragon | 0xD25BCA09 | U32 Best Dragon-Type Restricted Sparring Streak |
| KSparringDragonPartySlot1Species | 0xC18E2C05 | U16 Species ID of 1st PKM used in party |
| KSparringDragonPartySlot2Species | 0xC08E2A72 | U16 Species ID of 2nd PKM used in party |
| KSparringDragonPartySlot3Species | 0xBF8E28DF | U16 Species ID of 3rd PKM used in party |
| KSparringDragonPartySlot1Gender | 0xAEF960AC | U32 Gender ID of 1st PKM used in party |
| KSparringDragonPartySlot2Gender | 0xAFF9623F | U32 Gender ID of 2nd PKM used in party |
| KSparringDragonPartySlot3Gender | 0xB0F963D2 | U32 Gender ID of 3rd PKM used in party |
| KSparringDragonPartySlot1Form | 0x5C548FE0 | U32 Form ID of 1st PKM used in party |
| KSparringDragonPartySlot2Form | 0x5D549173 | U32 Form ID of 2nd PKM used in party |
| KSparringDragonPartySlot3Form | 0x5E549306 | U32 Form ID of 3rd PKM used in party |
| KSparringDragonPartySlot1EC | 0x1B9619A3 | U32 Encryption Constant of 1st PKM used in party |
| KSparringDragonPartySlot2EC | 0x1A961810 | U32 Encryption Constant of 2nd PKM used in party |
| KSparringDragonPartySlot3EC | 0x1D961CC9 | U32 Encryption Constant of 3rd PKM used in party |
| KSparringStreakDark | 0xCF5BC550 | U32 Best Dark-Type Restricted Sparring Streak |
| KSparringDarkPartySlot1Species | 0xD6F84432 | U16 Species ID of 1st PKM used in party |
| KSparringDarkPartySlot2Species | 0xD7F845C5 | U16 Species ID of 2nd PKM used in party |
| KSparringDarkPartySlot3Species | 0xD4F8410C | U16 Species ID of 3rd PKM used in party |
| KSparringDarkPartySlot1Gender | 0x768C477B | U32 Gender ID of 1st PKM used in party |
| KSparringDarkPartySlot2Gender | 0x758C45E8 | U32 Gender ID of 2nd PKM used in party |
| KSparringDarkPartySlot3Gender | 0x788C4AA1 | U32 Gender ID of 3rd PKM used in party |
| KSparringDarkPartySlot1Form | 0x2F9F850F | U32 Form ID of 1st PKM used in party |
| KSparringDarkPartySlot2Form | 0x2E9F837C | U32 Form ID of 2nd PKM used in party |
| KSparringDarkPartySlot3Form | 0x319F8835 | U32 Form ID of 3rd PKM used in party |
| KSparringDarkPartySlot1EC | 0xA1F76014 | U32 Encryption Constant of 1st PKM used in party |
| KSparringDarkPartySlot2EC | 0xA2F761A7 | U32 Encryption Constant of 2nd PKM used in party |
| KSparringDarkPartySlot3EC | 0xA3F7633A | U32 Encryption Constant of 3rd PKM used in party |
| KSparringStreakSteel | 0xD35E0A33 | U32 Best Steel-Type Restricted Sparring Streak |
| KSparringSteelPartySlot1Species | 0x72115D0B | U16 Species ID of 1st PKM used in party |
| KSparringSteelPartySlot2Species | 0x71115B78 | U16 Species ID of 2nd PKM used in party |
| KSparringSteelPartySlot3Species | 0x74116031 | U16 Species ID of 3rd PKM used in party |
| KSparringSteelPartySlot1Gender | 0x22DA9B9E | U32 Gender ID of 1st PKM used in party |
| KSparringSteelPartySlot2Gender | 0x23DA9D31 | U32 Gender ID of 2nd PKM used in party |
| KSparringSteelPartySlot3Gender | 0x20DA9878 | U32 Gender ID of 3rd PKM used in party |
| KSparringSteelPartySlot1Form | 0x1534992A | U32 Form ID of 1st PKM used in party |
| KSparringSteelPartySlot2Form | 0x16349ABD | U32 Form ID of 2nd PKM used in party |
| KSparringSteelPartySlot3Form | 0x13349604 | U32 Form ID of 3rd PKM used in party |
| KSparringSteelPartySlot1EC | 0x05C553E9 | U32 Encryption Constant of 1st PKM used in party |
| KSparringSteelPartySlot2EC | 0x04C55256 | U32 Encryption Constant of 2nd PKM used in party |
| KSparringSteelPartySlot3EC | 0x03C550C3 | U32 Encryption Constant of 3rd PKM used in party |
| KSparringStreakFairy | 0xD05BC6E3 | U32 Best Fairy-Type Restricted Sparring Streak |
| KSparringFairyPartySlot1Species | 0x02BFCC63 | U16 Species ID of 1st PKM used in party |
| KSparringFairyPartySlot2Species | 0x01BFCAD0 | U16 Species ID of 2nd PKM used in party |
| KSparringFairyPartySlot3Species | 0x04BFCF89 | U16 Species ID of 3rd PKM used in party |
| KSparringFairyPartySlot1Gender | 0x49D73CAA | U32 Gender ID of 1st PKM used in party |
| KSparringFairyPartySlot2Gender | 0x4AD73E3D | U32 Gender ID of 2nd PKM used in party |
| KSparringFairyPartySlot3Gender | 0x47D73984 | U32 Gender ID of 3rd PKM used in party |
| KSparringFairyPartySlot1Form | 0x77442151 | U32 Form ID of 1st PKM used in party |
| KSparringFairyPartySlot2Form | 0x76441FBE | U32 Form ID of 2nd PKM used in party |
| KSparringFairyPartySlot3Form | 0x74441C98 | U32 Form ID of 3rd PKM used in party |
| KSparringFairyPartySlot1EC | 0xC117C445 | U32 Encryption Constant of 1st PKM used in party |
| KSparringFairyPartySlot2EC | 0xC017C2B2 | U32 Encryption Constant of 2nd PKM used in party |
| KSparringFairyPartySlot3EC | 0xBF17C11F | U32 Encryption Constant of 3rd PKM used in party |
| KSparringFairyPartySlot1Sweet | 0xB14624FF | U32 Alcremie Sweet ID if 1st PKM used in party, otherwise -1 |
| KSparringFairyPartySlot2Sweet | 0xB046236C | U32 Alcremie Sweet ID if 2nd PKM used in party, otherwise -1 |
| KSparringFairyPartySlot3Sweet | 0xB3462825 | U32 Alcremie Sweet ID if 3rd PKM used in party, otherwise -1 |
| KRegielekiOrRegidragoPattern | 0xCF90B39A | U32 Chosen Pattern for Split-Decision Ruins (0 = not chosen, 1 = electric, 2 = dragon) |
| KFootprintPercentageCobalion | 0x4D50B655 | U32 Footprints of Cobalion collected on Crown Tundra; values go from 0-100 |
| KFootprintPercentageTerrakion | 0x771E4C88 | U32 Footprints of Terrakion collected on Crown Tundra; values from 0-100 |
| KFootprintPercentageVirizion | 0xAD67A297 | U32 Footprints of Virizion collected on Crown Tundra; values go from 0-100 |
| KPlayersInteractedOnline | 0x31A13425 | U32 Number of Players interacted with online |
| KMaxLairSpeciesID1Noted | 0x6F669A35 | U32 Max Lair Species 1 Noted |
| KMaxLairSpeciesID2Noted | 0x6F66951C | U32 Max Lair Species 2 Noted |
| KMaxLairSpeciesID3Noted | 0x6F6696CF | U32 Max Lair Species 3 Noted |
| KMaxLairEndlessStreak | 0x7F4B4B10 | U32 Endless Dynamax Adventure Best Streak |
| KMaxLairDisconnectStreak | 0x8EAEB8FF | U32 Value of 3 will have you pay a Dynite Ore fee upon entry |
| KMaxLairPeoniaSpeciesHint | 0xF26B9151 | U32 Species ID for Peonia to hint |
| KMaxLairRentalChoiceSeed | 0x0D74AA40 | U64 seed used to pick Dynamax Adventure rental and encounter templates |
| KGSTVictoriesTotal | 0x9D6727F6 | U32 Total Galarian Star Tournament victories |
| KGSTVictoriesAvery | 0x3934BEC0 | U32 Galarian Star Tournament victories with Avery |
| KGSTVictoriesKlara | 0xE9131991 | U32 Galarian Star Tournament victories with Klara |
| KGSTVictoriesMustard | 0x7742B542 | U32 Galarian Star Tournament victories with Mustard |
| KGSTVictoriesPeony | 0x9A535FA0 | U32 Galarian Star Tournament victories with Peony |
| KGSTVictoriesLeon | 0xFEE68CE1 | U32 Galarian Star Tournament victories with Leon |
| KGSTVictoriesBede | 0x2D0520CD | U32 Galarian Star Tournament victories with Bede |
| KGSTVictoriesMarnie | 0xFB5133BC | U32 Galarian Star Tournament victories with Marnie |
| KGSTVictoriesMilo | 0x24B9E3CC | U32 Galarian Star Tournament victories with Milo |
| KGSTVictoriesNessa | 0xB19386DE | U32 Galarian Star Tournament victories with Nessa |
| KGSTVictoriesKabu | 0x3576EE34 | U32 Galarian Star Tournament victories with Kabu |
| KGSTVictoriesPiers | 0xB95B1BB9 | U32 Galarian Star Tournament victories with Piers |
| KGSTVictoriesRaihan | 0x343E6FC1 | U32 Galarian Star Tournament victories with Raihan |
| KGSTVictoriesBea | 0x6371183B | U32 Galarian Star Tournament victories with Bea |
| KGSTVictoriesGordie | 0xA2C094C7 | U32 Galarian Star Tournament victories with Gordie |
| KGSTVictoriesAllister | 0x9E32AE34 | U32 Galarian Star Tournament victories with Allister |
| KGSTVictoriesMelony | 0x06C0FBC8 | U32 Galarian Star Tournament victories with Melony |
| KGSTVictoriesSordward | 0xE3ED8F16 | U32 Galarian Star Tournament victories with Sordward |
| KGSTVictoriesShielbert | 0xC0D49E2D | U32 Galarian Star Tournament victories with Shielbert |
| KGSTVictoriesHop | 0xEB07C276 | U32 Galarian Star Tournament victories with Hop |
| KGSTVictoriesOpal | 0xDBE374D7 | U32 Galarian Star Tournament victories with Opal |

## 11. Dónde está cada cosa dentro del juego (para el randomizador)

Rutas del RomFS según pkNX (el editor de Espada/Escudo de la misma gente que PKHeX). **Sin comprobar en nuestro .xci**.

| Qué | Ruta en el RomFS | Formato |
|---|---|---|
| Estadísticas, tipos, habilidades, MT/DT | bin/pml/personal/personal_total.bin | 0xB0 por entrada, como § 3 (offsets en PersonalInfo8SWSH.cs) |
| Movimientos por nivel | bin/pml/waza_oboe/wazaoboe_total.bin | 0x104 por entrada: (u16 movimiento, u16 nivel) hasta 0xFFFF |
| Movimientos huevo | bin/pml/tamago_waza/ | u16 lista por especie |
| Evoluciones | bin/pml/evolution/evo_XXX.bin | 8 entradas de 8 bytes: u16 método, u16 argumento, u16 especie, u8 forma, u8 nivel |
| Movimientos (potencia, tipo...) | bin/pml/waza/waza0000.wazabin ... | FlatBuffers, uno por movimiento |
| Entrenadores | bin/trainer/trainer_data/, trainer_poke/ | datos del entrenador + 0x20 por Pokémon |
| Encuentros salvajes, fijos, regalos, tiendas | bin/archive/field/resident/data_table.gfpak | gfpak (comprimido con Oodle) con FlatBuffers: encount_k.bin, encount_t.bin, ... |
| Textos | bin/message/Spanish/ | .dat cifrados (formato de Gen 7/8) |

Los cambios se cargan sin tocar el .xci con **LayeredFS** de Ryujinx: `portable/mods/contents/0100abf008968000/<nombre del mod>/romfs/<misma ruta>`. Así funciona también el mod de Y en Citra.

Para sacar el RomFS: `hactool -k prod.keys --romfsdir=romfs <el .nca del programa>` (primero `hactool -t xci --securedir=secure Pokemon Sword.xci`), o en Ryujinx: clic derecho en el juego > Extraer datos > RomFS.

## 12. Tablas de referencia

Tipos (número del juego): 0 Normal, 1 Lucha, 2 Volador, 3 Veneno, 4 Tierra, 5 Roca, 6 Bicho, 7 Fantasma, 8 Acero, 9 Fuego, 10 Agua, 11 Planta, 12 Eléctrico, 13 Psíquico, 14 Hielo, 15 Dragón, 16 Siniestro, 17 Hada, 18 Astral.

Naturalezas (número del juego): 0 Fuerte, 1 Huraña, 2 Audaz, 3 Firme, 4 Pícara, 5 Osada, 6 Dócil, 7 Plácida, 8 Agitada, 9 Floja, 10 Miedosa, 11 Activa, 12 Seria, 13 Alegre, 14 Ingenua, 15 Modesta, 16 Afable, 17 Mansa, 18 Tímida, 19 Alocada, 20 Serena, 21 Amable, 22 Grosera, 23 Cauta, 24 Rara.

### Objetos (número del juego)

1 Master Ball, 2 Ultra Ball, 3 Super Ball, 4 Poké Ball, 5 Safari Ball, 6 Malla Ball, 7 Buceo Ball, 8 Nido Ball, 9 Acopio Ball, 10 Turno Ball, 11 Lujo Ball, 12 Honor Ball, 13 Ocaso Ball, 14 Sana Ball, 15 Veloz Ball, 16 Gloria Ball, 17 Poción, 18 Antídoto, 19 Antiquemar, 20 Antihielo, 21 Despertar, 22 Antiparalizador, 23 Restaurar Todo, 24 Poción Máxima, 25 Hiperpoción, 26 Superpoción, 27 Cura Total, 28 Revivir, 29 Revivir Máximo, 30 Agua Fresca, 31 Refresco, 32 Limonada, 33 Leche Mu-mu, 34 Polvo Energía, 35 Raíz Energía, 36 Polvo Curación, 37 Hierba Revivir, 38 Éter, 39 Éter Máximo, 40 Elixir, 41 Elixir Máximo, 42 Galleta Lava, 43 Zumo de Baya, 44 Ceniza Sagrada, 45 Más PS, 46 Proteína, 47 Hierro, 48 Carbohidratos, 49 Calcio, 50 Caramelo Raro, 51 Más PP, 52 Zinc, 53 PP Máximos, 54 Barrita Plus, 55 Protección X, 56 Crítico X, 57 Ataque X, 58 Defensa X, 59 Velocidad X, 60 Precisión X, 61 Ataque Especial X, 62 Defensa Especial X, 63 Pokémuñeco, 64 Cola de Skitty, 65 Flauta Azul, 66 Flauta Amarilla, 67 Flauta Roja, 68 Flauta Negra, 69 Flauta Blanca, 70 Sal Cardumen, 71 Concha Cardumen, 72 Parte Roja, 73 Parte Azul, 74 Parte Amarilla, 75 Parte Verde, 76 Superrepelente, 77 Repelente Máximo, 78 Cuerda Huida, 79 Repelente, 80 Piedra Solar, 81 Piedra Lunar, 82 Piedra Fuego, 83 Piedra Trueno, 84 Piedra Agua, 85 Piedra Hoja, 86 Miniseta, 87 Seta Grande, 88 Perla, 89 Perla Grande, 90 Polvo Estelar, 91 Trozo de Estrella, 92 Pepita de Oro, 93 Escama Corazón, 94 Miel, 95 Abono Rápido, 96 Abono Lento, 97 Abono Fijador, 98 Abono Brote, 99 Fósil Raíz, 100 Fósil Garra, 101 Fósil Hélix, 102 Fósil Domo, 103 Ámbar Viejo, 104 Fósil Coraza, 105 Fósil Cráneo, 106 Hueso Raro, 107 Piedra Día, 108 Piedra Noche, 109 Piedra Alba, 110 Piedra Oval, 111 Piedra Espíritu, 112 Griseosfera, 113 Té, 114 (?), 115 Autógrafo, 116 HidroROM, 117 FulgoROM, 118 PiroROM, 119 CrioROM, 120 (?), 121 Caja de Pokémon, 122 Botiquín, 123 Estuche de MT, 124 Tarro de Caramelos, 125 Bolsillo de Mejoras, 126 Maleta, 127 Bolsillo de Captura, 128 Bolsillo de Combate, 129 (?), 130 (?), 131 (?), 132 (?), 133 (?), 134 Corazón Dulce, 135 Diamansfera, 136 Lustresfera, 137 Carta Inicial, 138 Carta Favoritos, 139 Carta Invitar, 140 Carta Gracias, 141 Carta Pregunta, 142 Carta Gustos, 143 Carta Respuesta, 144 Carta Puente S, 145 Carta Puente F, 146 Carta Puente A, 147 Carta Puente V, 148 Carta Puente P, 149 Baya Zreza, 150 Baya Atania, 151 Baya Meloc, 152 Baya Safre, 153 Baya Perasi, 154 Baya Zanama, 155 Baya Aranja, 156 Baya Caquic, 157 Baya Ziuela, 158 Baya Zidra, 159 Baya Higog, 160 Baya Wiki, 161 Baya Ango, 162 Baya Guaya, 163 Baya Pabaya, 164 Baya Frambu, 165 Baya Oram, 166 Baya Latano, 167 Baya Peragu, 168 Baya Pinia, 169 Baya Grana, 170 Baya Algama, 171 Baya Ispero, 172 Baya Meluce, 173 Baya Uvav, 174 Baya Tamate, 175 Baya Mais, 176 Baya Aostan, 177 Baya Rautan, 178 Baya Monli, 179 Baya Wikano, 180 Baya Plama, 181 Baya Sambia, 182 Baya Rudion, 183 Baya Andano, 184 Baya Caoca, 185 Baya Pasio, 186 Baya Gualot, 187 Baya Tamar, 188 Baya Rimoya, 189 Baya Pomaro, 190 Baya Kebia, 191 Baya Acardo, 192 Baya Kouba, 193 Baya Payapa, 194 Baya Yecana, 195 Baya Alcho, 196 Baya Drasi, 197 Baya Anjiro, 198 Baya Dillo, 199 Baya Baribá, 200 Baya Chilan, 201 Baya Lichi, 202 Baya Gonlan, 203 Baya Aslac, 204 Baya Yapati, 205 Baya Aricoc, 206 Baya Zonlan, 207 Baya Arabol, 208 Baya Enigma, 209 Baya Lagro, 210 Baya Chiri, 211 Baya Jaboca, 212 Baya Magua, 213 Polvo Brillo, 214 Hierba Blanca, 215 Brazal Firme, 216 Repartir Experiencia, 217 Garra Rápida, 218 Cascabel Alivio, 219 Hierba Mental, 220 Cinta Elección, 221 Roca del Rey, 222 Polvo Plata, 223 Moneda Amuleto, 224 Amuleto, 225 Rocío Bondad, 226 Diente Marino, 227 Escama Marina, 228 Bola de Humo, 229 Piedra Eterna, 230 Cinta Aguante, 231 Huevo Suerte, 232 Periscopio, 233 Revest. Metálico, 234 Restos, 235 Escama de Dragón, 236 Bola Luminosa, 237 Arena Fina, 238 Piedra Dura, 239 Semilla Milagro, 240 Gafas de Sol, 241 Cinturón Negro, 242 Imán, 243 Agua Mística, 244 Pico Afilado, 245 Flecha Venenosa, 246 Hielo Perpetuo, 247 Hechizo, 248 Cuchara Torcida, 249 Carbón, 250 Colmillo de Dragón, 251 Pañuelo de Seda, 252 Mejora, 253 Cascabel Concha, 254 Incienso Marino, 255 Incienso Suave, 256 Puño Suerte, 257 Polvo Metálico, 258 Hueso Grueso, 259 Puerro, 260 Pañuelo Rojo, 261 Pañuelo Azul, 262 Pañuelo Rosa, 263 Pañuelo Verde, 264 Pañuelo Amarillo, 265 Lupa, 266 Cinta Fuerte, 267 Gafas Especiales, 268 Cinturón de Experto, 269 Refleluz, 270 Vidasfera, 271 Hierba Única, 272 Toxisfera, 273 Llamasfera, 274 Polvo Veloz, 275 Banda Aguante, 276 Telescopio, 277 Metrónomo, 278 Bola Férrea, 279 Cola Plúmbea, 280 Lazo Destino, 281 Lodo Negro, 282 Roca Helada, 283 Roca Suave, 284 Roca Calor, 285 Roca Lluvia, 286 Garra Garfio, 287 Pañuelo Elección, 288 Toxiestrella, 289 Brazal Recio, 290 Cinto Recio, 291 Lente Recia, 292 Banda Recia, 293 Tobillera Recia, 294 Pesa Recia, 295 Muda Concha, 296 Raíz Grande, 297 Gafas Elección, 298 Tabla Llama, 299 Tabla Linfa, 300 Tabla Trueno, 301 Tabla Pradal, 302 Tabla Helada, 303 Tabla Fuerte, 304 Tabla Tóxica, 305 Tabla Terrax, 306 Tabla Cielo, 307 Tabla Mental, 308 Tabla Bicho, 309 Tabla Pétrea, 310 Tabla Terror, 311 Tabla Draco, 312 Tabla Oscura, 313 Tabla Acero, 314 Incienso Raro, 315 Incienso Roca, 316 Incienso Lento, 317 Incienso Acua, 318 Incienso Floral, 319 Incienso Duplo, 320 Incienso Puro, 321 Protector, 322 Electrizador, 323 Magmatizador, 324 Disco Extraño, 325 Tela Terrible, 326 Garra Afilada, 327 Colmillo Agudo, 328 MT01, 329 MT02, 330 MT03, 331 MT04, 332 MT05, 333 MT06, 334 MT07, 335 MT08, 336 MT09, 337 MT10, 338 MT11, 339 MT12, 340 MT13, 341 MT14, 342 MT15, 343 MT16, 344 MT17, 345 MT18, 346 MT19, 347 MT20, 348 MT21, 349 MT22, 350 MT23, 351 MT24, 352 MT25, 353 MT26, 354 MT27, 355 MT28, 356 MT29, 357 MT30, 358 MT31, 359 MT32, 360 MT33, 361 MT34, 362 MT35, 363 MT36, 364 MT37, 365 MT38, 366 MT39, 367 MT40, 368 MT41, 369 MT42, 370 MT43, 371 MT44, 372 MT45, 373 MT46, 374 MT47, 375 MT48, 376 MT49, 377 MT50, 378 MT51, 379 MT52, 380 MT53, 381 MT54, 382 MT55, 383 MT56, 384 MT57, 385 MT58, 386 MT59, 387 MT60, 388 MT61, 389 MT62, 390 MT63, 391 MT64, 392 MT65, 393 MT66, 394 MT67, 395 MT68, 396 MT69, 397 MT70, 398 MT71, 399 MT72, 400 MT73, 401 MT74, 402 MT75, 403 MT76, 404 MT77, 405 MT78, 406 MT79, 407 MT80, 408 MT81, 409 MT82, 410 MT83, 411 MT84, 412 MT85, 413 MT86, 414 MT87, 415 MT88, 416 MT89, 417 MT90, 418 MT91, 419 MT92, 420 MO01, 421 MO02, 422 MO03, 423 MO04, 424 MO05, 425 MO06, 426 (?), 427 (?), 428 Kit de Explorador, 429 Saca Botín, 430 Reglamento, 431 Poké Radar, 432 Tarjeta de Puntos, 433 Guía de Viaje, 434 Caja de Sellos, 435 Caja Corazón, 436 Bolsa de Sellos, 437 Bloc de Amigos, 438 Llave de la Central, 439 Talismán, 440 Llave Galaxia, 441 Cadena Roja, 442 Mapa, 443 Buscapelea, 444 Monedero, 445 Caña Vieja, 446 Caña Buena, 447 Supercaña, 448 Psydugadera, 449 Pokochera, 450 Bici, 451 Llave de la Suite, 452 Carta del Prof. Oak, 453 Pluma Lunar, 454 Carné de Socio, 455 Flauta Azur, 456 Ticket del Barco, 457 Pase de Concurso, 458 Piedra Magma, 459 Paquete, 460 Cupón 1, 461 Cupón 2, 462 Cupón 3, 463 Llave del Almacén, 464 Medicina Secreta, 465 Cámara Lucha, 466 Gracídea, 467 Llave Secreta, 468 Caja Bonguri, 469 Bloc Unown, 470 Plantabayas, 471 Zahorí, 472 Tarjeta Azul, 473 Cola de Slowpoke, 474 Cascabel Claro, 475 Llave Magnética, 476 Llave del Sótano, 477 Squirgadera, 478 Escama Roja, 479 Objeto Perdido, 480 Magnetopase, 481 Maquinaria, 482 Pluma Plateada, 483 Pluma Arcoíris, 484 Huevo Misterioso, 485 Bonguri Rojo, 486 Bonguri Azul, 487 Bonguri Amarillo, 488 Bonguri Verde, 489 Bonguri Rosa, 490 Bonguri Blanco, 491 Bonguri Negro, 492 Rapid Ball, 493 Nivel Ball, 494 Cebo Ball, 495 Peso Ball, 496 Amor Ball, 497 Amigo Ball, 498 Luna Ball, 499 Competi Ball, 500 Parque Ball, 501 Álbum, 502 Reproductor GB, 503 Cascabel Oleaje, 504 Caramelo Furia, 505 Tarjeta de Datos 01, 506 Tarjeta de Datos 02, 507 Tarjeta de Datos 03, 508 Tarjeta de Datos 04, 509 Tarjeta de Datos 05, 510 Tarjeta de Datos 06, 511 Tarjeta de Datos 07, 512 Tarjeta de Datos 08, 513 Tarjeta de Datos 09, 514 Tarjeta de Datos 10, 515 Tarjeta de Datos 11, 516 Tarjeta de Datos 12, 517 Tarjeta de Datos 13, 518 Tarjeta de Datos 14, 519 Tarjeta de Datos 15, 520 Tarjeta de Datos 16, 521 Tarjeta de Datos 17, 522 Tarjeta de Datos 18, 523 Tarjeta de Datos 19, 524 Tarjeta de Datos 20, 525 Tarjeta de Datos 21, 526 Tarjeta de Datos 22, 527 Tarjeta de Datos 23, 528 Tarjeta de Datos 24, 529 Tarjeta de Datos 25, 530 Tarjeta de Datos 26, 531 Tarjeta de Datos 27, 532 Esfera Verde, 533 Cápsula Candado, 534 Prisma Rojo, 535 Prisma Azul, 536 Misticristal, 537 Escama Bella, 538 Mineral Evolutivo, 539 Piedra Pómez, 540 Casco Dentado, 541 Globo Helio, 542 Tarjeta Roja, 543 Blanco, 544 Banda Atadura, 545 Tubérculo, 546 Pila, 547 Botón Escape, 548 Gema Fuego, 549 Gema Agua, 550 Gema Eléctrico, 551 Gema Planta, 552 Gema Hielo, 553 Gema Lucha, 554 Gema Veneno, 555 Gema Tierra, 556 Gema Volador, 557 Gema Psíquico, 558 Gema Bicho, 559 Gema Roca, 560 Gema Fantasma, 561 Gema Dragón, 562 Gema Siniestro, 563 Gema Acero, 564 Gema Normal, 565 Pluma Vigor, 566 Pluma Músculo, 567 Pluma Aguante, 568 Pluma Intelecto, 569 Pluma Mente, 570 Pluma Ímpetu, 571 Pluma Bella, 572 Fósil Tapa, 573 Fósil Pluma, 574 Tarjeta Libertad, 575 Regalosfera, 576 Ensueño Ball, 577 Pokéseñuelo, 578 Neceser, 579 Cráneo de Dragón, 580 Seta Aroma, 581 Maxipepita de Oro, 582 Sarta de Perlas, 583 Fragmento de Cometa, 584 Real de Cobre, 585 Real de Plata, 586 Real de Oro, 587 Ánfora Antigua, 588 Brazal Antiguo, 589 Efigie Antigua, 590 Corona Antigua, 591 Porcehelado, 592 Crítico X 2, 593 Velocidad X 2, 594 Ataque Especial X 2, 595 Defensa Especial X 2, 596 Defensa X 2, 597 Ataque X 2, 598 Precisión X 2, 599 Velocidad X 3, 600 Ataque Especial X 3, 601 Defensa Especial X 3, 602 Defensa X 3, 603 Ataque X 3, 604 Precisión X 3, 605 Velocidad X 6, 606 Ataque Especial X 6, 607 Defensa Especial X 6, 608 Defensa X 6, 609 Ataque X 6, 610 Precisión X 6, 611 Habilitador, 612 Tiraobjeto, 613 Activaobjeto, 614 Quitaestado, 615 Crítico X 3, 616 Orbe Claro, 617 Orbe Oscuro, 618 MT93, 619 MT94, 620 MT95, 621 Videomisor, 622 (?), 623 Envío 1, 624 Envío 2, 625 Envío 3, 626 Videomisor, 627 Caja de Insignias, 628 Punta ADN, 629 Punta ADN, 630 Pase, 631 Amuleto Oval, 632 Amuleto Iris, 633 Tarjeta Plasma, 634 Pañuelo Sucio, 635 Acromáquina, 636 Objeto Perdido, 637 Objeto Perdido, 638 Espejo Veraz, 639 Seguro de Debilidad, 640 Chaleco Asalto, 641 Holomisor, 642 Carta del Profesor, 643 Patines, 644 Tabla Duende, 645 Cápsula Habilidad, 646 Dulce de Nata, 647 Saquito Fragante, 648 Musgo Brillante, 649 Bola de Nieve, 650 Gafa Protectora, 651 Pokéflauta, 652 Abono Fértil, 653 Abono Sorpresa, 654 Abono Fructífero, 655 Abono Insólito, 656 Gengarita, 657 Gardevoirita, 658 Ampharosita, 659 Venusaurita, 660 Charizardita X, 661 Blastoisita, 662 Mewtwoita X, 663 Mewtwoita Y, 664 Blazikenita, 665 Medichamita, 666 Houndoomita, 667 Aggronita, 668 Banettita, 669 Tyranitarita, 670 Scizorita, 671 Pinsirita, 672 Aerodactylita, 673 Lucarita, 674 Abomasnowita, 675 Kangaskhanita, 676 Gyaradosita, 677 Absolita, 678 Charizardita Y, 679 Alakazamita, 680 Heracrossita, 681 Mawilita, 682 Manectricita, 683 Garchompita, 684 Latiasita, 685 Latiosita, 686 Baya Hibis, 687 Baya Biglia, 688 Baya Maranga, 689 Lotadgadera, 690 MT96, 691 MT97, 692 MT98, 693 MT99, 694 MT100, 695 Pase de la Central, 696 Megaaro, 697 Piedra Insólita, 698 Piedra Común, 699 Vale de Descuento, 700 Llave del Ascensor, 701 Abono del TMV, 702 Emblema de Kalos, 703 Guía de Aventura, 704 Estatuilla Rara, 705 Portalentillas, 706 Kit de Maquillaje, 707 Maleta, 708 Galette Luminalia, 709 Galleta Yantra, 710 Fósil Mandíbula, 711 Fósil Aleta, 712 Boleto Handsome, 713 Bici, 714 Holomisor, 715 Gema Hada, 716 Megacolgante, 717 Megaguante, 718 Bici de Carreras, 719 Bici Acrobática, 720 Wailmegadera, 721 Piezas Devon, 722 Saco de Hollín, 723 Llave del Sótano, 724 Kit de Pokécubos, 725 Carta a Máximo, 726 Ticket Eón, 727 Escáner, 728 Gafas Aislantes, 729 Meteorito, 730 Llave Habitación 1, 731 Llave Habitación 2, 732 Llave Habitación 4, 733 Llave Habitación 6, 734 Llave del Almacén, 735 Detector Devon, 736 Ticket del Barco, 737 MO07, 738 Bombona Devon, 739 Traje de Gala, 740 Vestido de Gala, 741 Traje Magma, 742 Traje Aqua, 743 Entrada para Dos, 744 Megapulsera, 745 Megacollar, 746 Megagafas, 747 Megaancla, 748 Megabroche, 749 Megatiara, 750 Megatobillera, 751 Meteorito, 752 Swampertita, 753 Sceptilita, 754 Sableynita, 755 Altarianita, 756 Galladita, 757 Audinita, 758 Metagrossita, 759 Sharpedonita, 760 Slowbronita, 761 Steelixita, 762 Pidgeotita, 763 Glalita, 764 Diancita, 765 Vasija de Castigo, 766 Megabrazalete, 767 Cameruptita, 768 Lopunnita, 769 Salamencita, 770 Beedrillita, 771 Meteorito, 772 Meteorito, 773 Piedra Activadora, 774 Fragmento Meteorito, 775 Flauta Eón, 776 Normastal Z, 777 Pirostal Z, 778 Hidrostal Z, 779 Electrostal Z, 780 Fitostal Z, 781 Criostal Z, 782 Lizastal Z, 783 Toxistal Z, 784 Geostal Z, 785 Aerostal Z, 786 Psicostal Z, 787 Insectostal Z, 788 Litostal Z, 789 Espectrostal Z, 790 Dracostal Z, 791 Nictostal Z, 792 Metalostal Z, 793 Feeristal Z, 794 Pikastal Z, 795 Chapa Plateada, 796 Chapa Dorada, 797 Pulsera Z, 798 Dueyestal Z, 799 Incinostal Z, 800 Primastal Z, 801 Tapistal Z, 802 Marshastal Z, 803 Alo-Raistal Z, 804 Snorlastal Z, 805 Eeveestal Z, 806 Mewstal Z, 807 Normastal Z, 808 Pirostal Z, 809 Hidrostal Z, 810 Electrostal Z, 811 Fitostal Z, 812 Criostal Z, 813 Lizastal Z, 814 Toxistal Z, 815 Geostal Z, 816 Aerostal Z, 817 Psicostal Z, 818 Insectostal Z, 819 Litostal Z, 820 Espectrostal Z, 821 Dracostal Z, 822 Nictostal Z, 823 Metalostal Z, 824 Feeristal Z, 825 Pikastal Z, 826 Dueyestal Z, 827 Incinostal Z, 828 Primastal Z, 829 Tapistal Z, 830 Marshastal Z, 831 Alo-Raistal Z, 832 Snorlastal Z, 833 Eeveestal Z, 834 Mewstal Z, 835 Ash-Pikastal Z, 836 Ash-Pikastal Z, 837 (?), 838 (?), 839 (?), 840 (?), 841 Zurrón, 842 Caña, 843 Máscara del Profesor, 844 Festicupón, 845 Piedra Brillante, 846 Nerviosfera, 847 Arca de Zygarde, 848 (?), 849 Piedra Hielo, 850 Buscamontura, 851 Ente Ball, 852 Malasada Maxi, 853 Néctar Rojo, 854 Néctar Amarillo, 855 Néctar Rosa, 856 Néctar Violeta, 857 Flauta Solar, 858 Flauta Lunar, 859 (?), 860 Nota Intrigante, 861 Baya Frambu Plateada, 862 Baya Frambu Dorada, 863 Baya Latano Plateada, 864 Baya Latano Dorada, 865 Baya Pinia Plateada, 866 Baya Pinia Dorada, 867 (?), 868 (?), 869 (?), 870 (?), 871 (?), 872 Llave Secreta, 873 Ticket del Barco, 874 Visor Silph, 875 Paquete, 876 Llave Magnética, 877 Dentadura de Oro, 878 Llave del Ascensor, 879 Cubresuelos, 880 Paracontacto, 881 Semilla Electro, 882 Semilla Psique, 883 Semilla Bruma, 884 Semilla Hierba, 885 Muelle Estirado, 886 Tiza, 887 Canica, 888 Pendiente, 889 Cristal Marino, 890 Hoja de Oro, 891 Hoja de Plata, 892 Bola de Arcilla, 893 Concha Tropical, 894 Hoja Escrita, 895 Hoja Escrita, 896 Ramo Pequeño, 897 (?), 898 (?), 899 (?), 900 Colonia, 901 Supercolonia, 902 Colonia Máxima, 903 Rokikos, 904 Disco Lucha, 905 Disco Volador, 906 Disco Veneno, 907 Disco Tierra, 908 Disco Roca, 909 Disco Bicho, 910 Disco Fantasma, 911 Disco Acero, 912 Disco Fuego, 913 Disco Agua, 914 Disco Planta, 915 Disco Eléctrico, 916 Disco Psíquico, 917 Disco Hielo, 918 Disco Dragón, 919 Disco Siniestro, 920 Disco Hada, 921 Solgaleostal Z, 922 Lunalastal Z, 923 Ultranecrostal Z, 924 Mimikyustal Z, 925 Lycanrostal Z, 926 Kommostal Z, 927 Solgaleostal Z, 928 Lunalastal Z, 929 Ultranecrostal Z, 930 Mimikyustal Z, 931 Lycanrostal Z, 932 Kommostal Z, 933 Superpulsera Z, 934 Pétalo Rosa, 935 Pétalo Naranja, 936 Pétalo Azul, 937 Pétalo Rojo, 938 Pétalo Verde, 939 Pétalo Amarillo, 940 Pétalo Violeta, 941 Flor Irisada, 942 Medalla Fulgor, 943 Necrosol, 944 Necroluna, 945 Necrosol, 946 Necroluna, 947 Cristal Z (Liam), 948 Poké Ball Ajena, 949 Cupón Eclosión, 950 Cupón Rebaja, 951 Cupón Botín, 952 Cupón Experiencia, 953 Cupón Amistad, 954 Cupón Reclamo, 955 Cupón Sigilo, 956 Cupón PS, 957 Cupón PP, 958 Cupón Refuerzo, 959 Cupón Captura, 960 Caramelo Vigor, 961 Caramelo Músculo, 962 Caramelo Aguante, 963 Caramelo Intelecto, 964 Caramelo Mente, 965 Caramelo Ímpetu, 966 Caramelo Vigor +, 967 Caramelo Músculo +, 968 Caramelo Aguante +, 969 Caramelo Intelecto +, 970 Caramelo Mente +, 971 Caramelo Ímpetu +, 972 Caramelo Vigor ++, 973 Caramelo Músculo ++, 974 Caramelo Aguante ++, 975 Caramelo Intelecto ++, 976 Caramelo Mente ++, 977 Caramelo Ímpetu ++, 978 Caramelo Bulbasaur, 979 Caramelo Charmander, 980 Caramelo Squirtle, 981 Caramelo Caterpie, 982 Caramelo Weedle, 983 Caramelo Pidgey, 984 Caramelo Rattata, 985 Caramelo Spearow, 986 Caramelo Ekans, 987 Caramelo Pikachu, 988 Caramelo Sandshrew, 989 Caramelo Nidoran♀, 990 Caramelo Nidoran♂, 991 Caramelo Clefairy, 992 Caramelo Vulpix, 993 Caramelo Jigglypuff, 994 Caramelo Zubat, 995 Caramelo Oddish, 996 Caramelo Paras, 997 Caramelo Venonat, 998 Caramelo Diglett, 999 Caramelo Meowth, 1000 Caramelo Psyduck, 1001 Caramelo Mankey, 1002 Caramelo Growlithe, 1003 Caramelo Poliwag, 1004 Caramelo Abra, 1005 Caramelo Machop, 1006 Caramelo Bellsprout, 1007 Caramelo Tentacool, 1008 Caramelo Geodude, 1009 Caramelo Ponyta, 1010 Caramelo Slowpoke, 1011 Caramelo Magnemite, 1012 Caramelo Farfetch’d, 1013 Caramelo Doduo, 1014 Caramelo Seel, 1015 Caramelo Grimer, 1016 Caramelo Shellder, 1017 Caramelo Gastly, 1018 Caramelo Onix, 1019 Caramelo Drowzee, 1020 Caramelo Krabby, 1021 Caramelo Voltorb, 1022 Caramelo Exeggcute, 1023 Caramelo Cubone, 1024 Caramelo Hitmonlee, 1025 Caramelo Hitmonchan, 1026 Caramelo Lickitung, 1027 Caramelo Koffing, 1028 Caramelo Rhyhorn, 1029 Caramelo Chansey, 1030 Caramelo Tangela, 1031 Caramelo Kangaskhan, 1032 Caramelo Horsea, 1033 Caramelo Goldeen, 1034 Caramelo Staryu, 1035 Caramelo Mr. Mime, 1036 Caramelo Scyther, 1037 Caramelo Jynx, 1038 Caramelo Electabuzz, 1039 Caramelo Pinsir, 1040 Caramelo Tauros, 1041 Caramelo Magikarp, 1042 Caramelo Lapras, 1043 Caramelo Ditto, 1044 Caramelo Eevee, 1045 Caramelo Porygon, 1046 Caramelo Omanyte, 1047 Caramelo Kabuto, 1048 Caramelo Aerodactyl, 1049 Caramelo Snorlax, 1050 Caramelo Articuno, 1051 Caramelo Zapdos, 1052 Caramelo Moltres, 1053 Caramelo Dratini, 1054 Caramelo Mewtwo, 1055 Caramelo Mew, 1056 Caramelo Meltan, 1057 Caramelo Magmar, 1058 (?), 1059 (?), 1060 (?), 1061 (?), 1062 (?), 1063 (?), 1064 (?), 1065 (?), 1066 (?), 1067 (?), 1068 (?), 1069 (?), 1070 (?), 1071 (?), 1072 (?), 1073 (?), 1074 Recomendación, 1075 Caja de Pokémon, 1076 Estrella Deseo, 1077 Maximuñequera, 1078 (?), 1079 (?), 1080 Caña, 1081 Bici Rotom, 1082 (?), 1083 (?), 1084 Salchichas, 1085 Lata de Darren, 1086 Lata de Bach, 1087 Lata de Habas, 1088 Pan de Molde, 1089 Pasta, 1090 Setas, 1091 Cola Ahumada, 1092 Puerro Grueso, 1093 Manzana Selecta, 1094 Huesos Finos, 1095 Patatas, 1096 Hierba Intensa, 1097 Verduras, 1098 Frituras, 1099 Huevo Duro, 1100 Kit de Acampada, 1101 (?), 1102 (?), 1103 Espada Oxidada, 1104 Escudo Oxidado, 1105 Ornitofósil, 1106 Ictiofósil, 1107 Dracofósil, 1108 Plesiofósil, 1109 Confite Fresa, 1110 Confite Corazón, 1111 Confite Fruto, 1112 Confite Trébol, 1113 Confite Flor, 1114 Confite Estrella, 1115 Confite Lazo, 1116 Manzana Dulce, 1117 Manzana Ácida, 1118 Espray Bucal, 1119 Mochila Escape, 1120 Botas Gruesas, 1121 Seguro de Fallo, 1122 Servicio Raro, 1123 Parasol Multiuso, 1124 Caramelo Exp. XS, 1125 Caramelo Exp. S, 1126 Caramelo Exp. M, 1127 Caramelo Exp. L, 1128 Caramelo Exp. XL, 1129 Caramelo Dinamax, 1130 DT00, 1131 DT01, 1132 DT02, 1133 DT03, 1134 DT04, 1135 DT05, 1136 DT06, 1137 DT07, 1138 DT08, 1139 DT09, 1140 DT10, 1141 DT11, 1142 DT12, 1143 DT13, 1144 DT14, 1145 DT15, 1146 DT16, 1147 DT17, 1148 DT18, 1149 DT19, 1150 DT20, 1151 DT21, 1152 DT22, 1153 DT23, 1154 DT24, 1155 DT25, 1156 DT26, 1157 DT27, 1158 DT28, 1159 DT29, 1160 DT30, 1161 DT31, 1162 DT32, 1163 DT33, 1164 DT34, 1165 DT35, 1166 DT36, 1167 DT37, 1168 DT38, 1169 DT39, 1170 DT40, 1171 DT41, 1172 DT42, 1173 DT43, 1174 DT44, 1175 DT45, 1176 DT46, 1177 DT47, 1178 DT48, 1179 DT49, 1180 DT50, 1181 DT51, 1182 DT52, 1183 DT53, 1184 DT54, 1185 DT55, 1186 DT56, 1187 DT57, 1188 DT58, 1189 DT59, 1190 DT60, 1191 DT61, 1192 DT62, 1193 DT63, 1194 DT64, 1195 DT65, 1196 DT66, 1197 DT67, 1198 DT68, 1199 DT69, 1200 DT70, 1201 DT71, 1202 DT72, 1203 DT73, 1204 DT74, 1205 DT75, 1206 DT76, 1207 DT77, 1208 DT78, 1209 DT79, 1210 DT80, 1211 DT81, 1212 DT82, 1213 DT83, 1214 DT84, 1215 DT85, 1216 DT86, 1217 DT87, 1218 DT88, 1219 DT89, 1220 DT90, 1221 DT91, 1222 DT92, 1223 DT93, 1224 DT94, 1225 DT95, 1226 DT96, 1227 DT97, 1228 DT98, 1229 DT99, 1230 MT00, 1231 Menta Huraña, 1232 Menta Firme, 1233 Menta Pícara, 1234 Menta Audaz, 1235 Menta Osada, 1236 Menta Agitada, 1237 Menta Floja, 1238 Menta Plácida, 1239 Menta Modesta, 1240 Menta Afable, 1241 Menta Alocada, 1242 Menta Mansa, 1243 Menta Serena, 1244 Menta Amable, 1245 Menta Cauta, 1246 Menta Grosera, 1247 Menta Miedosa, 1248 Menta Activa, 1249 Menta Alegre, 1250 Menta Ingenua, 1251 Menta Seria, 1252 Trozo Deseo, 1253 Tetera Agrietada, 1254 Tetera Rota, 1255 Supertapones, 1256 Fruta Tropical, 1257 Queso Mu-mu, 1258 Especias, 1259 Nata Fresca, 1260 Curri de Bote, 1261 Leche de Coco, 1262 Fideos de Bote, 1263 Hamburguesas, 1264 Especias Gigamax, 1265 Trocito Deseo, 1266 Bici Rotom, 1267 Amuleto Captura, 1268 (?), 1269 Carta Ajada, 1270 Autógrafo del Grupo, 1271 Libro de Sonia, 1272 (?), 1273 (?), 1274 (?), 1275 (?), 1276 (?), 1277 (?), 1278 Catálogo Rotom, 1279 ★And458, 1280 ★And15, 1281 ★And337, 1282 ★And603, 1283 ★And390, 1284 ★Sgr6879, 1285 ★Sgr6859, 1286 ★Sgr6913, 1287 ★Sgr7348, 1288 ★Sgr7121, 1289 ★Sgr6746, 1290 ★Sgr7194, 1291 ★Sgr7337, 1292 ★Sgr7343, 1293 ★Sgr6812, 1294 ★Sgr7116, 1295 ★Sgr7264, 1296 ★Sgr7597, 1297 ★Del7882, 1298 ★Del7906, 1299 ★Del7852, 1300 ★Psc596, 1301 ★Psc361, 1302 ★Psc510, 1303 ★Psc437, 1304 ★Psc8773, 1305 ★Lep1865, 1306 ★Lep1829, 1307 ★Boo5340, 1308 ★Boo5506, 1309 ★Boo5435, 1310 ★Boo5602, 1311 ★Boo5733, 1312 ★Boo5235, 1313 ★Boo5351, 1314 ★Hya3748, 1315 ★Hya3903, 1316 ★Hya3418, 1317 ★Hya3482, 1318 ★Hya3845, 1319 ★Eri1084, 1320 ★Eri472, 1321 ★Eri1666, 1322 ★Eri897, 1323 ★Eri1231, 1324 ★Eri874, 1325 ★Eri1298, 1326 ★Eri1325, 1327 ★Eri984, 1328 ★Eri1464, 1329 ★Eri1393, 1330 ★Eri850, 1331 ★Tau1409, 1332 ★Tau1457, 1333 ★Tau1165, 1334 ★Tau1791, 1335 ★Tau1910, 1336 ★Tau1346, 1337 ★Tau1373, 1338 ★Tau1412, 1339 ★CMa2491, 1340 ★CMa2693, 1341 ★CMa2294, 1342 ★CMa2827, 1343 ★CMa2282, 1344 ★CMa2618, 1345 ★CMa2657, 1346 ★CMa2646, 1347 ★UMa4905, 1348 ★UMa4301, 1349 ★UMa5191, 1350 ★UMa5054, 1351 ★UMa4295, 1352 ★UMa4660, 1353 ★UMa4554, 1354 ★UMa4069, 1355 ★UMa3569, 1356 ★UMa3323, 1357 ★UMa4033, 1358 ★UMa4377, 1359 ★UMa4375, 1360 ★UMa4518, 1361 ★UMa3594, 1362 ★Vir5056, 1363 ★Vir4825, 1364 ★Vir4932, 1365 ★Vir4540, 1366 ★Vir4689, 1367 ★Vir5338, 1368 ★Vir4910, 1369 ★Vir5315, 1370 ★Vir5359, 1371 ★Vir5409, 1372 ★Vir5107, 1373 ★Ari617, 1374 ★Ari553, 1375 ★Ari546, 1376 ★Ari951, 1377 ★Ori1713, 1378 ★Ori2061, 1379 ★Ori1790, 1380 ★Ori1903, 1381 ★Ori1948, 1382 ★Ori2004, 1383 ★Ori1852, 1384 ★Ori1879, 1385 ★Ori1899, 1386 ★Ori1543, 1387 ★Cas21, 1388 ★Cas168, 1389 ★Cas403, 1390 ★Cas153, 1391 ★Cas542, 1392 ★Cas219, 1393 ★Cas265, 1394 ★Cnc3572, 1395 ★Cnc3208, 1396 ★Cnc3461, 1397 ★Cnc3449, 1398 ★Cnc3429, 1399 ★Cnc3627, 1400 ★Cnc3268, 1401 ★Cnc3249, 1402 ★Com4968, 1403 ★Crv4757, 1404 ★Crv4623, 1405 ★Crv4662, 1406 ★Crv4786, 1407 ★Aur1708, 1408 ★Aur2088, 1409 ★Aur1605, 1410 ★Aur2095, 1411 ★Aur1577, 1412 ★Aur1641, 1413 ★Aur1612, 1414 ★Pav7790, 1415 ★Cet911, 1416 ★Cet681, 1417 ★Cet188, 1418 ★Cet539, 1419 ★Cet804, 1420 ★Cep8974, 1421 ★Cep8162, 1422 ★Cep8238, 1423 ★Cep8417, 1424 ★Cen5267, 1425 ★Cen5288, 1426 ★Cen551, 1427 ★Cen5459, 1428 ★Cen5460, 1429 ★CMi2943, 1430 ★CMi2845, 1431 ★Equ8131, 1432 ★Vul7405, 1433 ★UMi424, 1434 ★UMi5563, 1435 ★UMi5735, 1436 ★UMi6789, 1437 ★Crt4287, 1438 ★Lyr7001, 1439 ★Lyr7178, 1440 ★Lyr7106, 1441 ★Lyr7298, 1442 ★Ara6585, 1443 ★Sco6134, 1444 ★Sco6527, 1445 ★Sco6553, 1446 ★Sco5953, 1447 ★Sco5984, 1448 ★Sco6508, 1449 ★Sco6084, 1450 ★Sco5944, 1451 ★Sco6630, 1452 ★Sco6027, 1453 ★Sco6247, 1454 ★Sco6252, 1455 ★Sco5928, 1456 ★Sco6241, 1457 ★Sco6165, 1458 ★Tri544, 1459 ★Leo3982, 1460 ★Leo4534, 1461 ★Leo4357, 1462 ★Leo4057, 1463 ★Leo4359, 1464 ★Leo4031, 1465 ★Leo3852, 1466 ★Leo3905, 1467 ★Leo3773, 1468 ★Gru8425, 1469 ★Gru8636, 1470 ★Gru8353, 1471 ★Lib5685, 1472 ★Lib5531, 1473 ★Lib5787, 1474 ★Lib5603, 1475 ★Pup3165, 1476 ★Pup3185, 1477 ★Pup3045, 1478 ★Cyg7924, 1479 ★Cyg7417, 1480 ★Cyg7796, 1481 ★Cyg8301, 1482 ★Cyg7949, 1483 ★Cyg7528, 1484 ★Oct7228, 1485 ★Col1956, 1486 ★Col2040, 1487 ★Col2177, 1488 ★Gem2990, 1489 ★Gem2891, 1490 ★Gem2421, 1491 ★Gem2473, 1492 ★Gem2216, 1493 ★Gem2777, 1494 ★Gem2650, 1495 ★Gem2286, 1496 ★Gem2484, 1497 ★Gem2930, 1498 ★Peg8775, 1499 ★Peg8781, 1500 ★Peg39, 1501 ★Peg8308, 1502 ★Peg8650, 1503 ★Peg8634, 1504 ★Peg8684, 1505 ★Peg8450, 1506 ★Peg8880, 1507 ★Peg8905, 1508 ★Oph6556, 1509 ★Oph6378, 1510 ★Oph6603, 1511 ★Oph6149, 1512 ★Oph6056, 1513 ★Oph6075, 1514 ★Ser5854, 1515 ★Ser7141, 1516 ★Ser5879, 1517 ★Her6406, 1518 ★Her6148, 1519 ★Her6410, 1520 ★Her6526, 1521 ★Her6117, 1522 ★Her6008, 1523 ★Per936, 1524 ★Per1017, 1525 ★Per1131, 1526 ★Per1228, 1527 ★Per834, 1528 ★Per941, 1529 ★Phe99, 1530 ★Phe338, 1531 ★Vel3634, 1532 ★Vel3485, 1533 ★Vel3734, 1534 ★Aqr8232, 1535 ★Aqr8414, 1536 ★Aqr8709, 1537 ★Aqr8518, 1538 ★Aqr7950, 1539 ★Aqr8499, 1540 ★Aqr8610, 1541 ★Aqr8264, 1542 ★Cru4853, 1543 ★Cru4730, 1544 ★Cru4763, 1545 ★Cru4700, 1546 ★Cru4656, 1547 ★PsA8728, 1548 ★TrA6217, 1549 ★Cap7776, 1550 ★Cap7754, 1551 ★Cap8278, 1552 ★Cap8322, 1553 ★Cap7773, 1554 ★Sge7479, 1555 ★Car2326, 1556 ★Car3685, 1557 ★Car3307, 1558 ★Car3699, 1559 ★Dra5744, 1560 ★Dra5291, 1561 ★Dra6705, 1562 ★Dra6536, 1563 ★Dra7310, 1564 ★Dra6688, 1565 ★Dra4434, 1566 ★Dra6370, 1567 ★Dra7462, 1568 ★Dra6396, 1569 ★Dra6132, 1570 ★Dra6636, 1571 ★CVn4915, 1572 ★CVn4785, 1573 ★CVn4846, 1574 ★Aql7595, 1575 ★Aql7557, 1576 ★Aql7525, 1577 ★Aql7602, 1578 ★Aql7235, 1579 Maxipanal, 1580 Maxiseta, 1581 Rama de Galanuez, 1582 Brazal Galanuez, 1583 Tarjeta Chic, 1584 Pase Armadura, 1585 Bici Rotom, 1586 Bici Rotom, 1587 Amuleto Experiencia, 1588 Duralium, 1589 Amuleto Emblema, 1590 Riendas Unión, 1591 Riendas Unión, 1592 Corona Galanuez, 1593 Leyenda 1, 1594 Leyenda 2, 1595 Leyenda 3, 1596 Leyenda (?), 1597 Pase Corona, 1598 Corona Tallada, 1599 Pétalo Fulgor, 1600 Crin Blanca, 1601 Crin Negra, 1602 Zanahoria Nívea, 1603 Zanahoria Oscura, 1604 Maxinium, 1605 Semillas Zanahoria, 1606 Parche Habilidad, 1607 Riendas Unión, 1608 Calmasfera Tiempo, 1609 Calmasfera Espacio, 1610 Calmasfera, 1611 Cordón Unión, 1612 Bizcocho Clásico, 1613 Bonguri, 1614 Bizcocho Jubileo, 1615 Gragea Multi, 1616 Gragea Crítica, 1617 Aperitivo Elección, 1618 Encurtidoble, 1619 Bocadito Inversión, 1620 Helecho Rizado, 1621 Semilla Dominio, 1622 Poké Ball, 1623 (?), 1624 Hielo Eterno, 1625 Garra de Uxie, 1626 Diente de Azelf, 1627 Pluma de Mesprit, 1628 Guijarro Rojo, 1629 Flauta Celestial, 1630 Remedio, 1631 Superremedio, 1632 Miel Brillante, 1633 Espiga Vivaz, 1634 Haba Suculenta, 1635 Seta Esponjosa, 1636 Mineral Crocante, 1637 Madera, 1638 Hierba Regia, 1639 Calmasfera Pantano, 1640 Poké Ball, 1641 Super Ball, 1642 Ultra Ball, 1643 Pluma Ball, 1644 Pokémuñeca, 1645 (?), 1646 Bola Humareda, 1647 Bola Ruidosa, 1648 Bola Pegajosa, 1649 Trozo de Estrella, 1650 Cebo de Setas, 1651 Hierba Repelente, 1652 Cebo Meloso, 1653 Cebo de Grano, 1654 Cebo de Habas, 1655 Cebo Mineral, 1656 Poción, 1657 Superpoción, 1658 Hiperpoción, 1659 Poción Máxima, 1660 Restaurar Todo, 1661 Remedio, 1662 Superremedio, 1663 Hiperremedio, 1664 Barrita Plus, 1665 Bizcocho Jubileo, 1666 Cura Total, 1667 Revivir, 1668 Revivir Máximo, 1669 Píldora Éter, 1670 Píldora Elixir, 1671 Aerosol Sigilo, 1672 (?), 1673 Gragea Ofensiva, 1674 Gragea Defensiva, 1675 Gragea Crítica, 1676 Gragea Evasiva, 1677 Gragea Multi, 1678 Calmasfera Bosque, 1679 Pepita de Hierro, 1680 (?), 1681 Guijarro Negro, 1682 Guijarro Celeste, 1683 (?), 1684 Bola de Lodo, 1685 (?), 1686 Marimo Ruidoso, 1687 Fumibulbo, 1688 Bonguri Pocho, 1689 Bola de Nieve, 1690 Bola Pegajosa, 1691 Mineral Negro, 1692 Bloque de Turba, 1693 Aerosol Sigilo, 1694 Puerro Medicinal, 1695 Revibrote, 1696 Hierba Éter, 1697 (?), 1698 (?), 1699 Amuleto Sustituto 2, 1700 Amuleto Sustituto 3, 1701 Seta Espada, 1702 Seta Férrea, 1703 Seta Evasiva, 1704 Seta Crítica, 1705 Rábano Arenero, 1706 Amuleto Sustituto 4, 1707 Amuleto Sustituto 5, 1708 Trufa Dulce, 1709 Masa para Cebo, 1710 Poké Ball, 1711 Super Ball, 1712 Ultra Ball, 1713 Pluma Ball, 1714 (?), 1715 (?), 1716 Bola Ruidosa, 1717 Bola Humareda, 1718 (?), 1719 (?), 1720 Pokémuñeca, 1721 Calmasfera Volcán, 1722 Calmasfera Montaña, 1723 Calmasfera Nieve, 1724 Cebo Meloso, 1725 Cebo de Grano, 1726 Cebo de Habas, 1727 Cebo de Setas, 1728 Cebo Mineral, 1729 Bocadito Inversión, 1730 Aperitivo Elección, 1731 Encurtidoble, 1732 Amuleto Protector 1, 1733 Amuleto Protector 2, 1734 Amuleto Protector 3, 1735 Amuleto Protector 4, 1736 Amuleto Protector 5, 1737 Diario Rasgado, 1738 Amuleto Salud 1, 1739 Amuleto Salud 2, 1740 Amuleto Salud 3, 1741 Amuleto Salud 4, 1742 Amuleto Salud 5, 1743 Trozo de Losa, 1744 Cebo Basculegion, 1745 Diario Antiguo, 1746 Ala Ball, 1747 Aero Ball, 1748 Peso Ball, 1749 Kilo Ball, 1750 Quintal Ball, 1751 Ala Ball, 1752 Aero Ball, 1753 Peso Ball, 1754 Baya Lupu, 1755 Hiperremedio, 1756 Gragea Ofensiva, 1757 Gragea Defensiva, 1758 Gragea Evasiva, 1759 Polvo Esfuerzo, 1760 Grava Esfuerzo, 1761 Piedra Esfuerzo, 1762 Roca Esfuerzo, 1763 Medicina Secreta, 1764 Amuleto Sustituto 1, 1765 Objeto perdido, 1766 Objeto perdido, 1767 Objeto perdido, 1768 Objeto perdido, 1769 Objeto perdido, 1770 (?), 1771 Origen Ball, 1772 (?), 1773 (?), 1774 (?), 1775 (?), 1776 Mena Origen, 1777 Gran Diamansfera, 1778 Gran Lustresfera, 1779 Gran Griseosfera, 1780 Tabla Neutra, 1781 (?), 1782 Kit de Artesanía, 1783 Kilo Ball, 1784 Quintal Ball, 1785 Extraña Ball, 1786 Pokédex, 1787 Poema Antiguo 1, 1788 Poema Antiguo 2, 1789 Poema Antiguo 3, 1790 Poema Antiguo 4, 1791 (?), 1792 Poema Antiguo 5, 1793 Poema Antiguo 6, 1794 Poema Antiguo 7, 1795 Poema Antiguo 8, 1796 Poema Antiguo 9, 1797 Poema Antiguo 10, 1798 Poema Antiguo 11, 1799 Poema Antiguo 12, 1800 Poema Antiguo 13, 1801 Poema Antiguo 14, 1802 Poema Antiguo 15, 1803 Poema Antiguo 16, 1804 Poema Antiguo 17, 1805 Poema Antiguo 18, 1806 Poema Antiguo 19, 1807 Poema Antiguo 20, 1808 Esquirla Extraña S, 1809 Esquirla Extraña L, 1810 Taladro, 1811 Losa Kanto, 1812 Losa Johto, 1813 Losa Empatía, 1814 Losa Arcoíris, 1815 Losa Tormenta, 1816 Losa Mar, 1817 Losa Tierra, 1818 Losa Cielo, 1819 Losa Genética, 1820 Losa Inicio, 1821 Losa Distorsión, 1822 Reproductor DS, 1828 Tabla Legendaria, 1829 SmartRotom, 1830 Bocadillo, 1831 Poké Ball de Koraidon, 1832 Poké Ball de Miraidon, 1833 Orbe Teracristal, 1834 Libro Escarlata, 1835 Libro Púrpura, 1836 Cartera de Fuco, 1842 Bambú Pequeño, 1843 Bambú Grande, 1857 Manuscrito Sombras, 1858 Manuscrito Aguas, 1861 Armadura Maldita, 1862 Teralito Normal, 1863 Teralito Fuego, 1864 Teralito Agua, 1865 Teralito Eléctrico, 1866 Teralito Planta, 1867 Teralito Hielo, 1868 Teralito Lucha, 1869 Teralito Veneno, 1870 Teralito Tierra, 1871 Teralito Volador, 1872 Teralito Psíquico, 1873 Teralito Bicho, 1874 Teralito Roca, 1875 Teralito Fantasma, 1876 Teralito Dragón, 1877 Teralito Siniestro, 1878 Teralito Acero, 1879 Teralito Hada, 1880 Energía Potenciadora, 1881 Escudo Habilidad, 1882 Amuleto Puro, 1883 Hierba Copia, 1884 Guante de Boxeo, 1885 Capa Furtiva, 1886 Dado Trucado, 1888 Barra de Pan, 1889 Mayonesa, 1890 Kétchup, 1891 Mostaza, 1892 Mantequilla, 1893 Crema de Cacahuete, 1894 Salsa Picante, 1895 Sal, 1896 Pimienta, 1897 Yogur, 1898 Nata Montada, 1899 Queso Crema, 1900 Confitura de Bayas, 1901 Mermelada, 1902 Aceite de Oliva, 1903 Vinagre, 1904 Especia Oculta Dulce, 1905 Especia Oculta Salada, 1906 Especia Oculta Ácida, 1907 Especia Oculta Amarga, 1908 Especia Oculta Picante, 1909 Lechuga, 1910 Tomate, 1911 Tomate Cherri, 1912 Pepino, 1913 Pepinillo, 1914 Cebolla, 1915 Cebolla Roja, 1916 Pimiento Verde, 1917 Pimiento Rojo, 1918 Pimiento Amarillo, 1919 Aguacate, 1920 Panceta, 1921 Jamón Cocido, 1922 Jamón Serrano, 1923 Chorizo, 1924 Butifarra, 1925 Hamburguesa, 1926 Surimi de Klawf, 1927 Filete Ahumado, 1928 Filete Frito, 1929 Huevo Cocido, 1930 Tortilla, 1931 Tofu, 1932 Arroz, 1933 Fideos, 1934 Ensaladilla, 1935 Queso, 1936 Plátano, 1937 Fresa, 1938 Manzana, 1939 Kiwi, 1940 Piña, 1941 Jalapeño, 1942 Rábano Picante, 1943 Curri en Polvo, 1944 Wasabi, 1945 Berros, 1946 Albahaca, 1956 Colmillo de Venonat, 1957 Tierra de Diglett, 1958 Pelo de Meowth, 1959 Plumón de Psyduck, 1960 Pelo de Mankey, 1961 Pelo de Growlithe, 1962 Garra de Slowpoke, 1963 Tornillo de Magnemite, 1964 Toxinas de Grimer, 1965 Perla de Shellder, 1966 Gas de Gastly, 1967 Pelo de Drowzee, 1968 Electricidad de Voltorb, 1969 Garra de Scyther, 1970 Pelo de Tauros, 1971 Escama de Magikarp, 1972 Pegote de Ditto, 1973 Pelo de Eevee, 1974 Escama de Dratini, 1975 Pelo de Pichu, 1976 Pelo de Igglybuff, 1977 Lana de Mareep, 1978 Hoja de Hoppip, 1979 Hoja de Sunkern, 1980 Tesoro de Murkrow, 1981 Lágrima de Misdreavus, 1982 Pelo de Girafarig, 1983 Corteza de Pineco, 1984 Escama de Dunsparce, 1985 Púa de Qwilfish, 1986 Garra de Heracross, 1987 Garra de Sneasel, 1988 Garra de Teddiursa, 1989 Paquete de Delibird, 1990 Colmillo de Houndour, 1991 Uña de Phanpy, 1992 Pelo de Stantler, 1993 Garra de Larvitar, 1994 Pluma de Wingull, 1995 Pertenencia de Ralts, 1996 Néctar de Surskit, 1997 Esporas de Shroomish, 1998 Pelo de Slakoth, 1999 Sudor de Makuhita, 2000 Pelo de Azurill, 2001 Gema de Sableye, 2002 Sudor de Meditite, 2003 Secreción de Gulpin, 2004 Lava de Numel, 2005 Carbón de Torkoal, 2006 Perla de Spoink, 2007 Espina de Cacnea, 2008 Pluma de Swablu, 2009 Garra de Zangoose, 2010 Colmillo de Seviper, 2011 Secreción de Barboach, 2012 Retal de Shuppet, 2013 Hoja de Tropius, 2014 Pelo de Snorunt, 2015 Escama de Luvdisc, 2016 Escama de Bagon, 2017 Pluma de Starly, 2018 Muda de Kricketot, 2019 Colmillo de Shinx, 2020 Miel de Combee, 2021 Pelo de Pachirisu, 2022 Pelo de Buizel, 2023 Secreción de Shellos, 2024 Gas de Drifloon, 2025 Pelo de Stunky, 2026 Fragmento de Bronzor, 2027 Lágrima de Bonsly, 2028 Pertenencia de Happiny, 2029 Fragmento de Spiritomb, 2030 Escama de Gible, 2031 Pelo de Riolu, 2032 Arena de Hippopotas, 2033 Toxinas de Croagunk, 2034 Escama de Finneon, 2035 Baya de Snover, 2036 Electricidad de Rotom, 2037 Hoja de Petilil, 2038 Colmillo de Basculin, 2039 Garra de Sandile, 2040 Pelo de Zorua, 2041 Pestaña de Gothita, 2042 Pelo de Deerling, 2043 Esporas de Foongus, 2044 Secreción de Alomomola, 2045 Secreción de Tynamo, 2046 Escama de Axew, 2047 Pelo de Cubchoo, 2048 Hielo de Cryogonal, 2049 Cuchilla de Pawniard, 2050 Pluma de Rufflet, 2051 Escama de Deino, 2052 Pelo de Larvesta, 2053 Pluma de Fletchling, 2054 Polvo de Scatterbug, 2055 Mechón de Litleo, 2056 Polen de Flabébé, 2057 Hoja de Skiddo, 2058 Alga de Skrelp, 2059 Pinza de Clauncher, 2060 Plumón de Hawlucha, 2061 Pelo de Dedenne, 2062 Secreción de Goomy, 2063 Llave de Klefki, 2064 Hielo de Bergmite, 2065 Pelo de Noibat, 2066 Pelo de Yungoos, 2067 Cáscara de Crabrawler, 2068 Pluma de Oricorio, 2069 Roca de Rockruff, 2070 Aguijón de Mareanie, 2071 Lodo de Mudbray, 2072 Hoja de Fomantis, 2073 Gas de Salandit, 2074 Sudor de Bounsweet, 2075 Pelo de Oranguru, 2076 Pelo de Passimian, 2077 Arena de Sandygast, 2078 Garra de Komala, 2079 Retal de Mimikyu, 2080 Diente de Bruxish, 2081 Garra de Chewtle, 2082 Pelo de Skwovet, 2083 Escama de Arrokuda, 2084 Pluma de Rookidee, 2085 Electricidad de Toxel, 2086 Sudor de Falinks, 2087 Óxido de Cufant, 2088 Carbón de Rolycoly, 2089 Arena de Silicobra, 2090 Pelo de Indeedee, 2091 Púa de Pincurchin, 2092 Hilo de Snom, 2093 Pelo de Impidimp, 2094 Zumo de Applin, 2095 Fragmento de Sinistea, 2096 Pertenencia de Hatenna, 2097 Roca de Stonjourner, 2098 Plumón de Eiscue, 2099 Polvo de Dreepy, 2103 Pelo de Lechonk, 2104 Hilo de Tarountula, 2105 Garra de Nymble, 2106 Barro de Rellor, 2107 Cera de Greavard, 2108 Plumón de Flittle, 2109 Arena de Wiglett, 2110 Bigote de Dondozo, 2111 Carne de Veluza, 2112 Secreción de Finizen, 2113 Aceite de Smoliv, 2114 Semilla de Capsakid, 2115 Secreción de Tadbulb, 2116 Gas de Varoom, 2117 Óxido de Orthworm, 2118 Pelo de Tandemaus, 2119 Grasa de Cetoddle, 2120 Escama de Frigibax, 2121 Escama de Tatsugiri, 2122 Escama de Cyclizar, 2123 Pelo de Pawmi, 2126 Pluma de Wattrel, 2127 Pluma de Bombirdier, 2128 Pluma de Squawkabilly, 2129 Plumón de Flamigo, 2130 Pinza de Klawf, 2131 Sal de Nacli, 2132 Cristal de Glimmet, 2133 Tinta de Shroodle, 2134 Pelo de Fidough, 2135 Colmillo de Maschiff, 2136 Rama de Bramblin, 2137 Moneda de Gimmighoul, 2156 Pelo de Tinkatink, 2157 Hollín de Charcadet, 2158 Pliegue de Toedscool, 2159 Secreción de Wooper, 2160 MT100, 2161 MT101, 2162 MT102, 2163 MT103, 2164 MT104, 2165 MT105, 2166 MT106, 2167 MT107, 2168 MT108, 2169 MT109, 2170 MT110, 2171 MT111, 2172 MT112, 2173 MT113, 2174 MT114, 2175 MT115, 2176 MT116, 2177 MT117, 2178 MT118, 2179 MT119, 2180 MT120, 2181 MT121, 2182 MT122, 2183 MT123, 2184 MT124, 2185 MT125, 2186 MT126, 2187 MT127, 2188 MT128, 2189 MT129, 2190 MT130, 2191 MT131, 2192 MT132, 2193 MT133, 2194 MT134, 2195 MT135, 2196 MT136, 2197 MT137, 2198 MT138, 2199 MT139, 2200 MT140, 2201 MT141, 2202 MT142, 2203 MT143, 2204 MT144, 2205 MT145, 2206 MT146, 2207 MT147, 2208 MT148, 2209 MT149, 2210 MT150, 2211 MT151, 2212 MT152, 2213 MT153, 2214 MT154, 2215 MT155, 2216 MT156, 2217 MT157, 2218 MT158, 2219 MT159, 2220 MT160, 2221 MT161, 2222 MT162, 2223 MT163, 2224 MT164, 2225 MT165, 2226 MT166, 2227 MT167, 2228 MT168, 2229 MT169, 2230 MT170, 2231 MT171, 2232 MT172, 2233 MT173, 2234 MT174, 2235 MT175, 2236 MT176, 2237 MT177, 2238 MT178, 2239 MT179, 2240 MT180, 2241 MT181, 2242 MT182, 2243 MT183, 2244 MT184, 2245 MT185, 2246 MT186, 2247 MT187, 2248 MT188, 2249 MT189, 2250 MT190, 2251 MT191, 2252 MT192, 2253 MT193, 2254 MT194, 2255 MT195, 2256 MT196, 2257 MT197, 2258 MT198, 2259 MT199, 2260 MT200, 2261 MT201, 2262 MT202, 2263 MT203, 2264 MT204, 2265 MT205, 2266 MT206, 2267 MT207, 2268 MT208, 2269 MT209, 2270 MT210, 2271 MT211, 2272 MT212, 2273 MT213, 2274 MT214, 2275 MT215, 2276 MT216, 2277 MT217, 2278 MT218, 2279 MT219, 2280 MT220, 2281 MT221, 2282 MT222, 2283 MT223, 2284 MT224, 2285 MT225, 2286 MT226, 2287 MT227, 2288 MT228, 2289 MT229, 2311 Kit de Pícnic, 2313 Termo Academia, 2314 Termo Academia, 2315 Termo Lunares, 2316 Termo Rayas, 2317 Termo Rombos, 2318 Taza Academia, 2319 Taza Academia, 2320 Taza Raya Vertical, 2321 Taza Lunares, 2322 Taza Flores, 2323 Mantel Academia, 2324 Mantel Academia, 2325 Mantel Cuco, 2326 Mantel Naturaleza, 2327 Mantel Espectral, 2329 Pelota Academia, 2330 Pelota Academia, 2331 Pelota Marill, 2332 Pelota Ovillo, 2333 Pelota Cibernética, 2334 Palillo Dorado, 2335 Palillo Plateado, 2336 Palillo Bandera Roja, 2337 Palillo Bandera Azul, 2338 Palillo Pikachu, 2339 Palillo Pikaguiño, 2340 Palillo Eevee, 2341 Palillo Eevee Feliz, 2342 Palillo Ball Azul, 2344 Armadura Auspiciosa, 2345 Distintivo de Líder, 2348 Termo Rosa, 2349 Termo Azul, 2350 Termo Amarillo, 2351 Termo Metal Rojo, 2352 Termo Metal Amarillo, 2353 Termo Metal Azul, 2354 Termo Plateado, 2355 Taza Raya Horizontal, 2356 Taza Rombos, 2357 Taza Llamas, 2358 Taza Rosa, 2359 Taza Azul, 2360 Taza Amarilla, 2361 Taza Pikachu, 2362 Taza Eevee, 2363 Taza Slowpoke, 2364 Taza Plateada, 2365 Pelota Pilates, 2366 Mantel Cuadros Ámbar, 2367 Mantel Cuadros Azul, 2368 Mantel Cuadros Rojo, 2369 Mantel Hierba Alta, 2370 Mantel Combate, 2371 Mantel Monstruoso, 2372 Mantel Rayas, 2373 Mantel Rombos, 2374 Mantel Lunares, 2375 Mantel Malva, 2376 Mantel Menta, 2377 Mantel Beis, 2378 Mantel Amarillo, 2379 Mantel Azul, 2380 Mantel Rosa, 2381 Termo Dorado, 2382 Termo Bronceado, 2383 Taza Dorada, 2384 Taza Bronceada, 2385 Palillo Ball Verde, 2386 Palillo Ball Roja, 2387 Palillo Bengala, 2388 Palillo Heroico, 2389 Palillo Estrella, 2390 Palillo Corazón, 2391 Palillo Sombrilla, 2392 Palillo Flor Azul, 2393 Palillo Flor Naranja, 2394 Palillo Flor Rosa, 2395 Plato Azul, 2396 Plato Verde, 2397 Plato Naranja, 2398 Plato Rojo, 2399 Plato Blanco, 2400 Plato Amarillo, 2401 Pluma Feérica, 2402 Manzana Melosa, 2403 Cuenco Mediocre, 2404 Cuenco Exquisito, 2405 Máscara Turquesa, 2406 Máscara Cimiento, 2407 Máscara Fuente, 2408 Máscara Horno, 2409 Tarjeta Chic Verde, 2410 Fragmento de Cristal, 2411 Mochi Vigor, 2412 Mochi Músculo, 2413 Mochi Aguante, 2414 Mochi Intelecto, 2415 Mochi Mente, 2416 Mochi Ímpetu, 2417 Sillas Simples, 2418 Sillas Academia, 2419 Sillas Academia, 2420 Sillas Cucas, 2421 Sillas Naturaleza, 2422 Sillas Espectrales, 2423 Sillas Cuadros Ámbares, 2424 Sillas Cuadros Azules, 2425 Sillas Cuadros Rojas, 2426 Sillas Hierba Alta, 2427 Sillas Combate, 2428 Sillas Monstruosas, 2429 Sillas Rayas, 2430 Sillas Rombos, 2431 Sillas Lunares, 2432 Sillas Malvas, 2433 Sillas Menta, 2434 Sillas Beis, 2435 Sillas Amarillas, 2436 Sillas Azules, 2437 Sillas Rosas, 2438 Colmillo de Ekans, 2439 Garra de Sandshrew, 2440 Pelo de Cleffa, 2441 Pelo de Vulpix, 2442 Secreción de Poliwag, 2443 Liana de Bellsprout, 2444 Fragmento de Geodude, 2445 Gas de Koffing, 2446 Colmillo de Munchlax, 2447 Pelo de Sentret, 2448 Pluma de Hoothoot, 2449 Hilo de Spinarak, 2450 Pelo de Aipom, 2451 Aguijón de Yanma, 2452 Colmillo de Gligar, 2453 Lava de Slugma, 2454 Pelo de Swinub, 2455 Colmillo de Poochyena, 2456 Hoja de Lotad, 2457 Tallo de Seedot, 2458 Fragmento de Nosepass, 2459 Fluido de Volbeat, 2460 Fluido de Illumise, 2461 Cáscara de Corphish, 2462 Escama de Feebas, 2463 Fragmento de Duskull, 2464 Fragmento de Chingling, 2465 Sudor de Timburr, 2466 Hoja de Sewaddle, 2467 Pluma de Ducklett, 2468 Hollín de Litwick, 2469 Garra de Mienfoo, 2470 Pluma de Vullaby, 2471 Gema de Carbink, 2472 Rama de Phantump, 2473 Hilo de Grubbin, 2474 Polvo de Cutiefly, 2475 Escama de Jangmo-o, 2476 Plumón de Cramorant, 2477 Semilla de Morpeko, 2478 Polvo de Poltchageist, 2479 Mochi Reinicio, 2480 Paloselfi Rotom, 2481 Amuleto Cristalino, 2482 Metal Compuesto, 2483 Tarjeta Chic Azul, 2484 Hoja de Oddish, 2485 Aguijón de Tentacool, 2486 Plumón de Doduo, 2487 Pelo de Seel, 2488 Cáscara de Exeggcute, 2489 Sudor de Tyrogue, 2490 Colmillo de Rhyhorn, 2491 Tinta de Horsea, 2492 Pelo de Elekid, 2493 Pelo de Magby, 2494 Lágrima de Lapras, 2495 Fragmento de Porygon, 2496 Electricidad de Chinchou, 2497 Pelo de Snubbull, 2498 Pluma de Skarmory, 2499 Pintura de Smeargle, 2500 Pelo de Plusle, 2501 Pelo de Minun, 2502 Coraza de Trapinch, 2503 Garra de Beldum, 2504 Púa de Cranidos, 2505 Garra de Shieldon, 2506 Mechón de Blitzle, 2507 Garra de Drilbur, 2508 Algodón de Cottonee, 2509 Sudor de Scraggy, 2510 Pelo de Minccino, 2511 Gel de Solosis, 2512 Hilo de Joltik, 2513 Fragmento de Golett, 2514 Pelo de Espurr, 2515 Tinta de Inkay, 2516 Pluma de Pikipek, 2517 Hilo de Dewpider, 2518 Flor de Comfey, 2519 Caparazón de Minior, 2520 Nata de Milcery, 2521 Óxido de Duraludon, 2522 Galleta Articuno, 2523 Galleta Zapdos, 2524 Galleta Moltres, 2525 Galleta Raikou, 2526 Galleta Entei, 2527 Galleta Suicune, 2528 Galleta Lugia, 2529 Galleta Ho-Oh, 2530 Galleta Latias, 2531 Galleta Latios, 2532 Galleta Kyogre, 2533 Galleta Groudon, 2534 Galleta Rayquaza, 2535 Galleta Cobalion, 2536 Galleta Terrakion, 2537 Galleta Virizion, 2538 Galleta Reshiram, 2539 Galleta Zekrom, 2540 Galleta Kyurem, 2541 Galleta Solgaleo, 2542 Galleta Lunala, 2543 Galleta Necrozma, 2544 Galleta Kubfu, 2545 Galleta Glastrier, 2546 Galleta Spectrier, 2547 Disco Índigo, 2548 Palillo Ígneo, 2549 Teralito Astral, 2550 Baya Meloc Singular, 2551 Mantel Arándano, 2552 Sillas Arándano, 2553 Sincromisor, 2554 Meteorito, 2555 Libro Escarlata, 2556 Libro Púrpura, 2557 Libro de Brie, 2558 Semilla Dominio, 2559 Clefablita, 2560 Victreebelita, 2561 Starmita, 2562 Dragonitita, 2563 Meganiumita, 2564 Feraligatrita, 2565 Skarmorita, 2566 Froslassita, 2567 Heatranita, 2568 Darkrainita, 2569 Emboarita, 2570 Excadrillita, 2571 Scolipedita, 2572 Scraftita, 2573 Eelektrossita, 2574 Chandelurita, 2575 Chesnaughtita, 2576 Delphoxita, 2577 Greninjanita, 2578 Pyroarita, 2579 Floettita, 2580 Malamarita, 2581 Barbaraclita, 2582 Dragalgita, 2583 Hawluchanita, 2584 Zygardita, 2585 Drampanita, 2586 Zeraoranita, 2587 Falinksita, 2588 Llave Habitación 202, 2589 Supergalette Luminalia, 2590 Llave Laboratorio A, 2591 Llave Laboratorio B, 2592 Llave Laboratorio C, 2593 Llave Laboratorio M, 2594 Llave Laboratorio X, 2595 Piedrecita, 2596 Anillo Preciado, 2597 Amuleto de Naria Firmado, 2598 Basura Suculenta, 2599 Ramita Revitalizante, 2600 Enseres de Bárbara, 2601 Mantequilla de Luminalia, 2602 Supermantequilla, 2603 Hipermantequilla, 2604 Ultramantequilla, 2605 Mantequilla Máxima, 2606 Mantequilla D, 2607 Sal Gruesa de Hoenn, 2608 Especia Negra, 2609 Aceite de Arboliva, 2610 Caramelos Chispeantes, 2611 Carta Importante, 2612 Anillo Preciado, 2613 Pañuelo Mugriento, 2618 Megaesquirla, 2619 Tornillo Colorido, 2620 Amuleto de Naria Rojo, 2621 Amuleto de Naria Rojo, 2622 Amuleto de Naria Rojo, 2623 Amuleto de Naria Dorado, 2624 Amuleto de Naria Dorado, 2625 Amuleto de Naria Dorado, 2626 Amuleto de Naria Rosa, 2627 Amuleto de Naria Rosa, 2628 Amuleto de Naria Rosa, 2629 Amuleto de Naria Verde, 2630 Amuleto de Naria Verde, 2631 Amuleto de Naria Verde, 2632 Amuleto de Naria Azul, 2633 Amuleto de Naria Azul, 2634 Amuleto de Naria Azul, 2635 Raichunita X, 2636 Raichunita Y, 2637 Chimechita, 2638 Absolita Z, 2639 Staraptorita, 2640 Garchompita Z, 2641 Lucarita Z, 2642 Golurkita, 2643 Meowsticita, 2644 Crabominablita, 2645 Golisopodita, 2646 Magearnita, 2647 Scovillainita, 2648 Baxcaliburita, 2649 Tatsugirita, 2650 Glimmoranita, 2651 Baya Zreza D, 2652 Baya Atania D, 2653 Baya Meloc D, 2654 Baya Safre D, 2655 Baya Perasi D, 2656 Baya Aranja D, 2657 Baya Caquic D, 2658 Baya Ziuela D, 2659 Baya Zidra D, 2660 Baya Grana D, 2661 Baya Algama D, 2662 Baya Ispero D, 2663 Baya Meluce D, 2664 Baya Uvav D, 2665 Baya Tamate D, 2666 Baya Caoca D, 2667 Baya Pasio D, 2668 Baya Gualot D, 2669 Baya Tamar D, 2670 Baya Rimoya D, 2671 Baya Pomaro D, 2672 Baya Kebia D, 2673 Baya Acardo D, 2674 Baya Kouba D, 2675 Baya Payapa D, 2676 Baya Yecana D, 2677 Baya Alcho D, 2678 Baya Drasi D, 2679 Baya Anjiro D, 2680 Baya Dillo D, 2681 Baya Baribá D, 2682 Baya Chilan D, 2683 Baya Hibis D, 2684 Pan de Naria.

