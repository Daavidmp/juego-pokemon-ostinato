#===============================================================================
# Pokemon Ostinato - La llegada a Sonaja (guion OSTINATO-v5-GUION-SONAJA-LLEGADA.md)
#
#   1. ESCALERA DEL METRO (mapa 45): al subir al rellano, Lira (evento "Lira")
#      se acerca, habla, COMBATE (equipos [LIRA,Lira,3..5] del PBS, uno por
#      inicial) y se queda con Kaia: "subimos juntas". Interruptor 98.
#   2. LA CIUDAD (mapa 44): al salir por la boca del metro (tras el cartel,
#      evento SalirASonaja) Lira junto a Kaia: "Uaaala... El gimnasio".
#      Interruptor 99.
#   3. LA PUERTA DE EL LOCAL: Bombo, el segurata (evento "Bombo", se le habla)
#      explica que esta cerrado y que se baila. Las tres casillas de la puerta
#      del gimnasio (mapa 44) llevan al interior (mapa 20) SOLO con el
#      interruptor 100 "Sonaja: El Local abierto" en ON; si no, Bombo dice
#      "Cerrado" y la echa un paso atras.
#   Lira sigue a Kaia (mapas 44 y 45) mientras el 98 este en ON y el 100 apagado:
#   un evento que atraviesa todo y va hacia ella cuando se separan.
#   Las frases salen del guion maestro (SonLir, SonLle, SonBom) en la banda.
#===============================================================================
module OstSonaja
  MAPA_ESCALERA = 45
  MAPA_CIUDAD   = 44
  SW_ESCALERA   = 98     # el combate de la escalera esta hecho (Lira acompana a Kaia)
  SW_LLEGADA    = 99     # la salida a la ciudad ya vista
  SW_ABIERTO    = 100    # El Local abierto (de noche, tras los tres bailes)
  FILA_RELLANO  = 8      # al llegar a esta fila (o mas arriba) del 45 sale Lira
  VAR_LIRA      = 66     # el inicial de Lira: 1, 2 o 3 (lo pone 014_EleccionYCombate)
  MUSICA_LIRA   = "Lira te para"
  MUSICA_VOL    = 80
  ARTES = {
    "izq" => ["DlgLira.png", 174, 465, "DlgNomLira"],
    "der" => ["DlgKaia.png", 1333, 503, "DlgNomKaia"]
  }

  @corriendo = false

  # quien habla en el guion maestro => de que lado sale (retratos de Lira y Kaia; Bombo, sin retrato)
  LADOS = { "Lira" => "izq", "Kaia" => "der", "Bombo" => "pnj" }

  def self.texto(prefijo, desde, hasta, lados = nil)
    return (desde..hasta).map do |k|
      cod = sprintf("%s%02d", prefijo, k)
      lado = lados.is_a?(Array) ? lados[k - desde] : lados
      if !lado
        t = OstDlg.textos[cod]
        lado = (t && LADOS[t[0]]) || "izq"
      end
      [cod, lado]
    end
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

  # la casilla libre mas pegada a Kaia (para ponerle a Lira al lado)
  def self.casilla_junto_a_kaia
    [[-1, 0], [1, 0], [0, 1], [0, -1]].each do |dx, dy|
      x = $game_player.x + dx
      y = $game_player.y + dy
      next if !$game_map.valid?(x, y)
      next if !$game_map.passable?(x, y, 0)
      return [x, y]
    end
    return nil
  end

  def self.junto_a_kaia(l)
    return if !l
    c = casilla_junto_a_kaia
    return if !c
    l.moveto(c[0], c[1])
    OstMapa.mirarse(l, $game_player)
    l.turn_toward_player rescue nil
    OstMapa.mirarse($game_player, l)
  end

  #--- 1. la escalera ---------------------------------------------------------
  def self.toca_escalera?
    return false if !$game_switches || $game_switches[SW_ESCALERA]
    return false if !$game_map || $game_map.map_id != MAPA_ESCALERA
    return false if !$game_player || $game_player.y > FILA_RELLANO
    return !lira.nil?
  end

  def self.acercarse(l)
    destino = casilla_junto_a_kaia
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
      ganado = TrainerBattle.start(:LIRA, "Lira", 3 + j)
    rescue => e
      echoln("OstSonaja: el combate de Lira no ha podido empezar: #{e.message}") rescue nil
    end
    return ganado
  end

  def self.escalera
    l = lira
    return if !l
    antes = nil
    begin
      antes = $game_system.getPlayingBGM
      antes = antes.clone if antes
      pbBGMPlay(MUSICA_LIRA, MUSICA_VOL)
    rescue
    end
    acercarse(l)
    OstDlg.esperar(0.3)
    OstDlg.run(texto("SonLir", 0, 11), ARTES)
    ganado = combatir
    OstDlg.esperar(0.4)
    if ganado
      OstDlg.run(texto("SonLir", 12, 13), ARTES)
    else
      OstDlg.run(texto("SonLir", 14, 18), ARTES)
    end
    OstDlg.run(texto("SonLir", 19, 20), ARTES)
    $game_switches[SW_ESCALERA] = true
    refrescar
    begin
      antes ? pbBGMPlay(antes) : $game_map.autoplay
    rescue
    end
  end

  #--- 2. la salida a la ciudad (la llama el evento SalirASonaja tras el cartel) --
  def self.llegada
    return if !$game_switches[SW_ESCALERA] || $game_switches[SW_LLEGADA]
    $game_switches[SW_LLEGADA] = true
    l = lira
    return if !l
    junto_a_kaia(l)
    refrescar
    OstDlg.run(texto("SonLle", 0, 7), ARTES)
  end

  #--- 3. Bombo y la puerta ------------------------------------------------------
  def self.bombo
    ev = nil
    begin
      ev = pbMapInterpreter.get_self
    rescue
      ev = nil
    end
    ev ||= OstMapa.evento("Bombo")
    l = lira
    junto_a_kaia(l) if l && $game_switches[SW_ESCALERA] && (l.x - $game_player.x).abs + (l.y - $game_player.y).abs > 2
    clave = [$game_map.map_id, ev ? ev.id : 0, "A"]
    primera = !$game_self_switches[clave]
    if primera
      $game_self_switches[clave] = true
      guion = texto("SonBom", 0, 28)
      guion += texto("SonBom", 29, 29)
    else
      guion = texto("SonBom", 30, 30)
    end
    hablar(ev, guion)
  end

  def self.hablar(ev, guion)
    ok = false
    begin
      ok = OstDlg.pnj_preparar(ev) if ev
    rescue StandardError => e
      echoln("OstSonaja.hablar: #{e.class}: #{e.message}") rescue nil
      ok = false
    end
    begin
      OstDlg.run(guion, ARTES)
    ensure
      begin
        OstDlg.pnj_soltar if ok
      rescue
      end
    end
  end

  # tocar la puerta de El Local con el 100 apagado: Bombo, y un paso atras
  def self.cerrado
    ev = OstMapa.evento("Bombo")
    hablar(ev, texto("SonBom", 30, 30))
    OstinatoLaboratorio.mover($game_player, [PBMoveRoute::DOWN])
  end

  #--- Lira sigue a Kaia ------------------------------------------------------------
  def self.sigue?
    return false if !$game_switches || !$game_switches[SW_ESCALERA] || $game_switches[SW_ABIERTO]
    return false if !$game_map || ![MAPA_ESCALERA, MAPA_CIUDAD].include?($game_map.map_id)
    return true
  end

  def self.seguir
    return if @corriendo || !sigue?
    return if pbMapInterpreterRunning?
    return if !$game_player || $game_player.moving?
    return if $game_temp && ($game_temp.message_window_showing || $game_temp.player_transferring || $game_temp.in_battle)
    l = lira
    return if !l || l.moving? || l.move_route_forcing
    d = (l.x - $game_player.x).abs + (l.y - $game_player.y).abs
    if d > 6
      junto_a_kaia(l)       # se ha quedado muy atras (o se acaba de entrar al mapa)
    elsif d > 1
      l.move_speed = $game_player.move_speed
      l.move_toward_player
    end
  end

  def self.comprobar
    return if @corriendo || !$game_map
    return if pbMapInterpreterRunning?
    return if !$game_player || $game_player.moving?
    return if $game_temp && ($game_temp.message_window_showing || $game_temp.player_transferring || $game_temp.in_battle)
    if toca_escalera?
      @corriendo = true
      begin
        escalera
      ensure
        @corriendo = false
      end
    else
      seguir
    end
  end

  # al entrar a un mapa con Lira de acompanante, sale pegada a Kaia
  def self.al_entrar
    return if !sigue?
    l = lira
    junto_a_kaia(l) if l
  end
end

class Scene_Map
  alias ostsonaja_update update
  def update
    ostsonaja_update
    OstSonaja.comprobar
  end
end

EventHandlers.add(:on_enter_map, :ostinato_sonaja_lira,
  proc { |_old_map_id|
    OstSonaja.al_entrar
  }
)
