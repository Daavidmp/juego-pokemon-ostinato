#===============================================================================
# Pokemon Ostinato - La eleccion y el primer combate contra Lira
#
#   Escenas 5 y 6 del Acto 0 (OSTINATO-ACTO0, p. 14 y 16), montadas las dos en
#   el laboratorio:
#
#   LA ELECCION. Kaia entra en el laboratorio con los tres iniciales detras
#   (interruptores 85, 86 y 87). Dejan de seguirla y se quedan en el suelo,
#   delante de la mesa: son los eventos "Mudkip lab", "Fennekin lab" y
#   "Sprigatito lab" del mapa 7, que salen con su "devuelto" (74, 75, 76) y
#   se quitan con su "se lo han llevado" (88, 89, 90). Arce habla, Kaia elige
#   (Var 7, "Starter elegido": 1, 2 o 3) y Lira se queda el de la DERECHA
#   del de Kaia (lo decidio David): Mudkip -> Fennekin -> Sprigatito ->
#   Mudkip. Var 66 = el de Lira. Al final Arce las manda a salir por el sur.
#   (La pregunta de que siente Kaia, Var 65, se quito del guion.)
#   Interruptor 77 (el 0027 del guion): Lira ya ha elegido. El tercero se
#   queda en el suelo del laboratorio todo el juego.
#
#   EL COMBATE. Al bajar Kaia por la sala para irse, a media altura (fila
#   LINEA), Lira la para. Hablan con las frases de la escena 6, sale la
#   animacion "LIRA TE DESAFIA" (estilo del "nuevo rival" del Smash: negro,
#   rayos, la silueta) y combaten: un Pokemon a nivel 5, se puede perder. Al
#   acabar, sus frases segun el resultado y se va por la puerta (interruptor
#   78). La salida sur sigue cerrada hasta despedirse de Blanca (021).
#
#   Textos: EleTxt, EleOpc y RivTxt (recursos/dialogos_ostinato.txt, el guion
#   maestro, con recursos/herramientas/textos_guion.ps1).
#===============================================================================

#-------------------------------------------------------------------------------
# Elegir una opcion dentro del pergamino de Kaia. opciones: PNG de texto de
# una linea (sin ".png"). Devuelve el indice elegido. Va en alta resolucion,
# como el resto de dialogos (OstDlg.hd_subir).
#-------------------------------------------------------------------------------
module OstDlg
  def self.elegir(opciones, retrato = ["DlgKaia.png", 1333, 503])
    estado = {}
    hd_subir(estado)
    e = gw.to_f / ART_W
    vp = Viewport.new(0, 0, gw, gh)
    vp.z = 99999
    datos = CAJAS["der"]
    cara = Sprite.new(vp)
    cara.bitmap = bmp(DIR + retrato[0])
    cara.zoom_x = cara.zoom_y = e
    cara.x = (retrato[1] * e).to_i
    cara.y = (retrato[2] * e).to_i
    cara.z = 10
    cara.opacity = 0
    caja = Sprite.new(vp)
    caja.bitmap = bmp(DIR + datos[0])
    caja.zoom_x = caja.zoom_y = e
    caja.x = (datos[1] * e).to_i
    caja.y = (datos[2] * e).to_i
    caja.z = 20
    caja.opacity = 0
    # el papel del recuadro va de y=650 a y=813 (centro, 731): las filas se
    # centran ahi en alto, con mas aire cuando son pocas. Las letras de los
    # PNG de opcion van de y=20 a y=56; se recortan de 16 a 60.
    n = opciones.length
    muchas = n > 3
    paso = { 1 => 0, 2 => 58, 3 => 50 }[n] || 38
    esc  = muchas ? 0.86 : 1.0
    alto = ((n - 1) * paso + 36 * esc)
    y0   = (731 - alto / 2 - 4 * esc).round
    x0   = datos[1] + 150
    filas = []
    opciones.each_with_index do |png, i|
      s = Sprite.new(vp)
      s.bitmap = bmp(DIR + png + ".png")
      s.src_rect = Rect.new(0, 16, s.bitmap.width, 44) if s.bitmap
      s.zoom_x = s.zoom_y = e * esc
      s.x = (x0 * e).to_i
      s.y = ((y0 + i * paso) * e).to_i
      s.z = 22
      s.opacity = 0
      filas.push(s)
    end
    # la flecha de elegir (la hoja de "seguir" no sale mientras se elige)
    flecha = Sprite.new(vp)
    flecha.bitmap = bmp(DIR + "DlgFlecha.png")
    flecha.zoom_x = flecha.zoom_y = e * esc
    flecha.z = 23
    flecha.opacity = 0
    sel = 0
    colocar = proc do |t|
      filas.each_with_index { |s, i| s.opacity = (i == sel) ? caja.opacity : (caja.opacity * 0.5).to_i }
      vaiven = (1 - Math.cos(t * 2 * Math::PI / 54.0)) * 2.5
      flecha.x = ((x0 - 36 + vaiven) * e).to_i
      flecha.y = ((y0 + sel * paso + 6 * esc) * e).to_i
      flecha.opacity = caja.opacity
    end
    begin
      while caja.opacity < 255
        caja.opacity = [caja.opacity + 24, 255].min
        cara.opacity = caja.opacity
        colocar.call(0)
        tick
      end
      t = 0
      loop do
        t += 1
        tick
        if Input.trigger?(Input::UP)
          sel = (sel - 1) % filas.length
          pbPlayCursorSE rescue nil
        elsif Input.trigger?(Input::DOWN)
          sel = (sel + 1) % filas.length
          pbPlayCursorSE rescue nil
        elsif Input.trigger?(Input::C)
          pbPlayDecisionSE rescue nil
          break
        end
        colocar.call(t)
      end
      while caja.opacity > 0
        caja.opacity = [caja.opacity - 24, 0].max
        cara.opacity = caja.opacity
        colocar.call(t)
        tick
      end
    ensure
      filas.each { |s| soltar(s) }
      soltar(flecha); soltar(caja); soltar(cara)
      begin; vp.dispose; rescue; end
      hd_bajar(estado)
    end
    return sel
  end
end

#-------------------------------------------------------------------------------
module OstinatoEleccion
  MAPA = 7
  ESPECIES = [:MUDKIP, :FENNEKIN, :SPRIGATITO]
  NOMBRES  = ["Mudkip", "Fennekin", "Sprigatito"]   # el de su seguidor
  SW_SIGUE    = [85, 86, 87]
  SW_DEVUELTO = [74, 75, 76]
  SW_LLEVADO  = [88, 89, 90]
  SW_ELEGIDO  = 77     # Lira ya ha elegido (SW 0027 del guion)
  SW_COMBATE  = 78     # combate hecho: se abre la salida sur (SW 0028)
  VAR_INICIAL = 7      # "Starter elegido" de Essentials: 1, 2 o 3
  VAR_SIENTE  = 65     # que siente Kaia (Var 0015 del guion): 1..4
  VAR_LIRA    = 66     # el inicial de Lira: 1, 2 o 3
  KAIA_X = 17          # donde se planta Kaia, delante de los tres
  KAIA_Y = 10
  LINEA  = 16          # al bajar hasta esta fila para irse, Lira la para
  PUERTA_X = 13        # la puerta del laboratorio
  PUERTA_Y = 23
  NIVEL = 5

  ARTES_COMBATE = {
    "izq" => ["DlgLira.png", 174, 465, "DlgNomLira"],
    "der" => ["DlgKaia.png", 1333, 503, "DlgNomKaia"]
  }

  def self.texto(prefijo, desde, hasta, lado)
    (desde..hasta).map { |k| [sprintf("%s%02d", prefijo, k), lado.is_a?(Array) ? lado[k - desde] : lado] }
  end

  def self.lira
    return OstMapa.evento("Lira")
  end

  def self.refrescar
    $game_map.need_refresh = true
    begin
      $game_map.refresh
      OstMapa.sprites
    rescue
    end
  end

  #--- escena 5 ----------------------------------------------------------------
  def self.toca_elegir?
    return false if !$game_switches || $game_switches[SW_ELEGIDO]
    return SW_SIGUE.all? { |s| $game_switches[s] }
  end

  # Los tres dejan de seguirla y aparecen en el suelo, delante de la mesa.
  def self.dejarlos
    pbFadeOutIn do
      NOMBRES.each do |n|
        begin
          Followers.remove(n)
        rescue
        end
      end
      SW_SIGUE.each { |s| $game_switches[s] = false }
      SW_DEVUELTO.each { |s| $game_switches[s] = true }
      begin
        $game_player.moveto(KAIA_X, KAIA_Y)
        $game_player.turn_up
        $game_player.center(KAIA_X, KAIA_Y)
      rescue
      end
      refrescar
    end
  end

  def self.elegir
    dejarlos
    OstDlg.esperar(0.4)
    artes = OstinatoLaboratorio::ARTES
    # Arce los recibe, Lira protesta por que elija Kaia primero, y Arce le
    # pregunta a Kaia quien sera su companero
    OstDlg.run(texto("EleTxt", 0, 7, ["izq", "izq", "izq", "izq2", "izq", "izq2", "izq", "izq"]), artes)
    # Desde el 2026-12-10 ya no sale el recuadro con la lista: Kaia se mueve
    # libre, va hasta uno de los tres y le habla; la banda pregunta si lo
    # quiere (EleTxt20-22, Si/No). Lo recoge comprobar -> preguntar.
  end

  # Kaia ya puede elegir: los tres en el suelo y nadie se ha llevado ninguno.
  # (Sale de los interruptores, asi que sobrevive a guardar y cargar.)
  def self.eligiendo?
    return false if !$game_switches || $game_switches[SW_ELEGIDO] || @corriendo
    return false if SW_SIGUE.any? { |s| $game_switches[s] }
    return false if SW_LLEVADO.any? { |s| $game_switches[s] }
    return SW_DEVUELTO.all? { |s| $game_switches[s] }
  end

  # mientras elige no puede bajar de esta fila (ni irse del laboratorio)
  LIMITE_Y = 12

  # el inicial que Kaia tiene justo delante (0, 1, 2) o nil
  def self.inicial_delante
    return nil if !$game_map || $game_map.map_id != MAPA || !$game_player
    d = $game_player.direction
    x = $game_player.x + (d == 6 ? 1 : d == 4 ? -1 : 0)
    y = $game_player.y + (d == 2 ? 1 : d == 8 ? -1 : 0)
    NOMBRES.each_with_index do |n, i|
      ev = OstMapa.evento(n + " lab") rescue nil
      next if !ev || ev.x != x || ev.y != y
      next if ev.character_name.to_s == ""
      return i
    end
    return nil
  end

  def self.pedir(i)
    @pedido = i
  end

  def self.preguntar(i)
    r = OstDlg.preguntar(sprintf("EleTxt%02d", 20 + i), ["EleOpc03", "EleOpc04"])
    elegido(i) if r == 0
  end

  def self.elegido(i)
    artes = OstinatoLaboratorio::ARTES
    $game_variables[VAR_INICIAL] = i + 1
    $game_switches[SW_LLEVADO[i]] = true
    refrescar
    begin
      pbAddPokemon(ESPECIES[i], NIVEL)
    rescue
      pbAddPokemonSilent(ESPECIES[i], NIVEL) rescue nil
    end
    OstDlg.run(texto("EleTxt", 8, 8, "izq"), artes)      # Muy buena eleccion.
    # y Arce le da 15 Poke Balls y 5 Pociones (2026-12-10)
    OstDlg.run(texto("EleTxt", 23, 23, "izq"), artes)
    begin
      $bag.add(:POKEBALL, 15)
      $bag.add(:POTION, 5)
    rescue
    end
    OstDlg.run([["EleTxt24", "cap"]], {})
    # Lira coge el de la derecha del de Kaia
    j = (i + 1) % 3
    $game_variables[VAR_LIRA] = j + 1
    OstDlg.run(texto("EleTxt", 9, 9, "izq2"), artes)     # Me toca a mi entonces. Elegire a este.
    $game_switches[SW_LLEVADO[j]] = true
    refrescar
    # Arce le da a Kaia el estuche de medallas de Dolce (objeto clave MEDALCASE), sin decir de
    # quien es (lore v5; Sol lo reconoce en el gimnasio 1). A Lira le da uno normal.
    OstDlg.run(texto("EleTxt", 14, 14, "izq"), artes)
    begin
      $bag.add(:MEDALCASE)
    rescue
    end
    OstDlg.run([["EleTxt15", "cap"]], {})
    OstDlg.run(texto("EleTxt", 16, 19, ["der", "izq", "izq", "izq2"]), artes)
    # y Arce las manda al sur
    OstDlg.run(texto("EleTxt", 13, 13, "izq"), artes)
    $game_switches[SW_ELEGIDO] = true
    refrescar
  end

  #--- escena 6 ----------------------------------------------------------------
  def self.toca_combate?
    return false if !$game_switches || !$game_switches[SW_ELEGIDO] || $game_switches[SW_COMBATE]
    return $game_player.y >= LINEA
  end

  # Lira se acerca a Kaia desde donde este y se miran.
  def self.acercarse
    l = lira
    return if !l
    destino = nil
    [[0, -1], [-1, 0], [1, 0], [0, 1]].each do |dx, dy|
      x = $game_player.x + dx
      y = $game_player.y + dy
      next if !$game_map.passable?(x, y, 0)
      destino = [x, y]
      break
    end
    if destino
      pasos = OstMapa.camino(l, destino[0], destino[1])
      OstinatoLaboratorio.mover(l, pasos) if pasos && pasos.length > 0
    end
    OstMapa.mirarse(l, $game_player)
    OstMapa.mirarse($game_player, l)
  end

  def self.combatir
    j = ($game_variables[VAR_LIRA] || 1) - 1
    j = 0 if j < 0 || j > 2
    ganado = false
    begin
      setBattleRule("canLose")
      setBattleRule("backdrop", "laboratorio")
      ganado = TrainerBattle.start(:LIRA, "Lira", j)
    rescue => e
      echoln("OstinatoEleccion: el combate no ha podido empezar: #{e.message}") rescue nil
    end
    return ganado
  end

  def self.irse
    l = lira
    return if !l
    pasos = OstMapa.camino(l, PUERTA_X, PUERTA_Y) || []
    # empieza a andar hacia la salida, se para, y le dice lo ultimo
    OstinatoLaboratorio.mover(l, pasos[0, 3]) if pasos.length > 0
    OstMapa.mirarse(l, $game_player)
    OstDlg.run(texto("RivTxt", 17, 18, "izq"), ARTES_COMBATE)
    pasos = OstMapa.camino(l, PUERTA_X, PUERTA_Y) || []
    OstinatoLaboratorio.mover(l, pasos) if pasos.length > 0
    OstDlg.esperar(0.2)
    OstMapa.quitar(l)
  end

  # Musica de cuando Lira para a Kaia (2026-12-10, Suno "Sneak Peek"): suena
  # desde que Lira se acerca hasta el combate y, como en los juegos clasicos,
  # vuelve al acabar mientras hablan y se va. Luego, la del laboratorio.
  MUSICA_LIRA = "Lira te para"
  MUSICA_VOL  = 80

  def self.combate
    antes = nil
    begin
      antes = $game_system.getPlayingBGM
      antes = antes.clone if antes
      pbBGMPlay(MUSICA_LIRA, MUSICA_VOL)
    rescue
    end
    acercarse
    OstDlg.esperar(0.3)
    OstDlg.run(texto("RivTxt", 0, 6, ["izq", "der", "izq", "der", "izq", "izq", "izq"]), ARTES_COMBATE)
    ganado = combatir
    OstDlg.esperar(0.4)
    if ganado
      OstDlg.run(texto("RivTxt", 8, 10, "izq"), ARTES_COMBATE)
    else
      OstDlg.run(texto("RivTxt", 11, 12, "izq") + [["pausa", 1.5]] + texto("RivTxt", 13, 13, "izq"), ARTES_COMBATE)
    end
    OstDlg.run(texto("RivTxt", 14, 16, ["izq", "der", "izq"]), ARTES_COMBATE)
    irse
    $game_switches[SW_COMBATE] = true
    refrescar
    begin
      if antes
        pbBGMPlay(antes)
      else
        $game_map.autoplay
      end
    rescue
    end
  end

  #-----------------------------------------------------------------------------
  def self.comprobar
    return if @corriendo
    return if !$game_map || $game_map.map_id != MAPA
    return if !$game_player || $game_player.moving?
    return if $game_temp && ($game_temp.message_window_showing ||
                             $game_temp.player_transferring || $game_temp.in_battle)
    if @pedido
      i = @pedido
      @pedido = nil
      @corriendo = true
      begin
        preguntar(i)
      ensure
        @corriendo = false
      end
    elsif toca_elegir?
      @corriendo = true
      begin
        elegir
      ensure
        @corriendo = false
      end
    elsif toca_combate?
      @corriendo = true
      begin
        combate
      ensure
        @corriendo = false
      end
    end
  end
end

# Mientras elige: hablarle a uno de los tres pregunta (en vez de su acotacion
# EleTxt12), y no se puede bajar de LIMITE_Y.
class Game_Player
  alias ostinato_eleccion_there check_event_trigger_there
  def check_event_trigger_there(triggers)
    if triggers.include?(0) && OstinatoEleccion.eligiendo? &&
       !$game_system.map_interpreter.running?
      i = OstinatoEleccion.inicial_delante
      if i
        OstinatoEleccion.pedir(i)
        return true
      end
    end
    return ostinato_eleccion_there(triggers)
  end

  alias ostinato_eleccion_passable passable?
  def passable?(x, y, dir, strict = false)
    if dir == 2 && y + 1 > OstinatoEleccion::LIMITE_Y && OstinatoEleccion.eligiendo?
      return false
    end
    return ostinato_eleccion_passable(x, y, dir, strict)
  end
end

class Scene_Map
  alias ostinato_eleccion_update update
  def update
    ostinato_eleccion_update
    OstinatoEleccion.comprobar
  end
end

# La animacion "LIRA TE DESAFIA" de antes del combate esta en 015_DesafioLira.rb.
