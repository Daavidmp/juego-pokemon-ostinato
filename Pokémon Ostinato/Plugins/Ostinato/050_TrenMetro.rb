#===============================================================================
# Pokemon Ostinato - El tren del metro de Sonaja (mapa "Metro Sonaja")
#-------------------------------------------------------------------------------
# Un tren de 3 vagones (Graphics/Pictures/Metro/tren_0.png, 1142x120) que NO viene solo: el
# jugador lo LLAMA desde la maquina de billetes del anden (evento del mapa: "Quieres
# esperar al metro?", si/no; si dice que si, OstTren.llamar). Entonces entra por la boca
# del tunel de la izquierda, frena en el anden, espera y sale por la derecha; hasta que
# no se vuelva a llamar la via esta vacia. Va sobre la via (filas 11-13 del mapa, y = 352),
# con las luces SIEMPRE iguales (sin parpadeo) y una vibracion de 1 px al moverse.
# LA LUZ DE ENTRADA: con el tren parado aparece, SOLO sobre el suelo del anden pegado a la
# via, un charco de luz calida que late suave (tren_luz.png) para indicar por donde entra
# Kaia: ella baja desde el anden, no por detras del tren. Las puertas no se abren.
# Hay una luz por cada puerta del tren (6: dos por vagon), cada una en el centro de la
# puerta del tren: enfrente de ella, algo a la derecha (casillas 7, 12, 17, 22, 26 y 31). OstTren.luz_visible? y
# OstTren.entradas_tiles dicen cuando y donde estan las luces: el
# teleport al interior del tren se engancha ahi (aun por hacer).
# Solo se ve entre las dos paredes laterales (x 128 a 1150 del mapa): fuera de ahi "esta
# dentro del tunel". El mapa se busca por nombre (MapInfos).
#===============================================================================
module OstTren
  MAPA     = "Metro Sonaja"
  DIR      = "Graphics/Pictures/Metro/"
  Y        = 326     # px del mapa donde empieza a dibujarse el tren: 22 px por encima de la via, tapando el borde gris del anden y la franja amarilla lisa (pegado al anden)
  ALTO     = 120     # 3,75 casillas (el tren de antes, 1142x120, a 1,25: ahora 1142x120, mas ancho que el anden: lo cortan las paredes de los tuneles)
  PEGAR    = 4       # filas de arriba del dibujo que no se pintan (el borde del techo)
  X_IZQ    = 128     # donde acaba la pared de la izquierda
  X_DER    = 1150    # donde empieza la pared de la derecha
  X_PARADA = 68      # donde queda parado el borde izquierdo del tren
  RETRASO  = 40      # fotogramas (40 por segundo) desde que se llama al tren hasta que empieza a llegar
  LLEGADA  = 300     # frenando
  PARADO   = 600     # parado en el anden (15 s): tiempo para llegar a una puerta y entrar
  SALIDA   = 260     # arrancando
  Z_TREN   = 800     # por ENCIMA de los personajes (Kaia): su z es el de su y en pantalla, menos de 800; por debajo de la oscuridad (1500) y de las ventanas
  CADA     = 5       # fotogramas por cada medio ciclo de la vibracion mientras se mueve
  SONIDO   = nil     # nombre de un SE para cuando llega (de momento sin sonido)
  LUZ_DX   = [86, 283, 460, 657, 831, 1031]   # centro de cada luz de entrada, desde el borde izquierdo del tren (px): las 6 puertas: justo enfrente de cada una (en el anden, perpendicular al tren) y 12 px a la derecha del centro de la puerta
  LUZ_Y    = 290     # y (px del mapa) del sprite de la luz (120x60): un charco de luz SOLO sobre el suelo del anden, entre la fila 9 y la linea amarilla; no toca el tren
  LUZ_ENTRA = 24     # fotogramas que tarda en encenderse la luz al parar el tren
  # LA MAQUINA DE LLAMAR (la de billetes, casillas 16-17, fila 6) se nota: un pulso de luz en
  # su pantalla mientras no hay tren, y un icono de accion (burbuja con "!") que flota encima
  # cuando el jugador esta cerca. Los dos se apagan al llamar al tren.
  MAQ_LUZ_X   = 525  # centro de la pantalla de la maquina (px del mapa)
  MAQ_LUZ_Y   = 184
  MAQ_ICONO_X = 533  # centro de la maquina; el borde de arriba del icono va en MAQ_ICONO_Y
  MAQ_ICONO_Y = 76   # justo encima del aplique de la pared que hay sobre la maquina (no lo tapa)
  MAQ_X       = 16.5 # casilla (x) de la maquina
  MAQ_RADIO   = 2.5  # el icono sale a esta distancia (casillas), con el jugador en las filas 6 a 9

  @luz = false
  @fase = :espera
  @llamado = false

  def self.activo?(map_id)
    return (pbGetMapNameFromId(map_id) rescue "") == MAPA
  end

  # donde entra Kaia: las casillas del anden pegadas a la via, justo encima de cada luz
  def self.entradas_tiles
    return LUZ_DX.map { |dx| [((X_PARADA + dx) / 32).floor, 10] }
  end

  def self.fase=(f); @fase = f; end
  def self.fase; return @fase; end
  def self.llamado?; return @llamado; end
  def self.limpiar_llamada; @llamado = false; end

  # el jugador llama al tren (maquina de billetes del anden). Devuelve false si ya viene o
  # esta en el anden: el evento dice entonces "el metro ya viene".
  def self.llamar
    return false if @fase != :espera || @llamado
    @llamado = true
    return true
  end

  # los mensajes de la maquina, en la banda negra de los dialogos (046_DialogoBanda)
  def self.decir(texto)
    OstDlg::Banda.new({}).run([[:frase, texto, "cap", nil, [texto], nil]])
  end

  def self.pregunta_y_llamada
    return if OstDlg.preguntar("Quieres esperar al metro?", ["Si", "No"]) != 0
    if llamar
      decir("Esperas al metro...")
    else
      decir("El metro ya viene.")
    end
  end

  def self.luz_visible?; return @luz; end
  def self.luz_visible=(v); @luz = v; end
end

class OstTrenMetro
  def initialize(viewport, map)
    @vp = viewport
    @map = map
    @sub = Game_Map::X_SUBPIXELS
    @suby = Game_Map::Y_SUBPIXELS
    @disposed = false
    @bmp = (Bitmap.new(OstTren::DIR + "tren_0.png") rescue nil)
    @bmp_luz = (Bitmap.new(OstTren::DIR + "tren_luz.png") rescue nil)
    return if !@bmp
    @ancho = @bmp.width
    @x_ini = OstTren::X_IZQ - @ancho
    @x = @x_ini
    @spr = Sprite.new(@vp)
    @spr.z = OstTren::Z_TREN
    @spr.bitmap = @bmp
    @spr.visible = false
    @luces = []
    if @bmp_luz
      OstTren::LUZ_DX.each do |dx|
        l = Sprite.new(@vp)
        l.z = 6
        l.bitmap = @bmp_luz
        l.blend_type = 1
        l.opacity = 0
        @luces.push(l)
      end
    end
    @bmp_mluz = (Bitmap.new(OstTren::DIR + "maquina_luz.png") rescue nil)
    @bmp_icono = (Bitmap.new(OstTren::DIR + "icono_llamar.png") rescue nil)
    if @bmp_mluz
      @mluz = Sprite.new(@vp)
      @mluz.z = 6
      @mluz.bitmap = @bmp_mluz
      @mluz.blend_type = 1
      @mluz.opacity = 0
    end
    if @bmp_icono
      @icono = Sprite.new(@vp)
      @icono.z = 900
      @icono.bitmap = @bmp_icono
      @icono.opacity = 0
    end
    @icono_op = 0
    @t = 0
    @tf = 0
    @fase = :espera
    @esp = 0
    OstTren.fase = :espera
    OstTren.limpiar_llamada
    OstTren.luz_visible = false
  end

  def disposed?; return @disposed; end

  def dispose
    return if @disposed
    ([@spr, @mluz, @icono] + (@luces || [])).each { |s| s.dispose if s && !s.disposed? }
    [@bmp, @bmp_luz, @bmp_mluz, @bmp_icono].each { |b| b.dispose if b && !b.disposed? }
    OstTren.luz_visible = false
    OstTren.fase = :espera
    OstTren.limpiar_llamada
    @disposed = true
  end

  def cambiar(fase)
    @fase = fase
    @tf = 0
    OstTren.fase = fase
    pbSEPlay(OstTren::SONIDO) if fase == :llega && OstTren::SONIDO
  end

  def update
    return if @disposed || !@bmp
    @t += 1
    @tf += 1
    case @fase
    when :espera
      if OstTren.llamado?
        @esp += 1
        if @esp >= OstTren::RETRASO
          OstTren.limpiar_llamada
          @esp = 0
          cambiar(:llega)
        end
      else
        @esp = 0
      end
    when :llega
      k = [@tf.to_f / OstTren::LLEGADA, 1.0].min
      @x = @x_ini + (OstTren::X_PARADA - @x_ini) * (1 - (1 - k) ** 3)
      cambiar(:parado) if @tf >= OstTren::LLEGADA
    when :parado
      @x = OstTren::X_PARADA
      cambiar(:sale) if @tf >= OstTren::PARADO
    when :sale
      k = [@tf.to_f / OstTren::SALIDA, 1.0].min
      @x = OstTren::X_PARADA + (OstTren::X_DER - OstTren::X_PARADA) * (k ** 3)
      cambiar(:espera) if @tf >= OstTren::SALIDA
    end
    OstTren.luz_visible = (@fase == :parado && @tf >= OstTren::LUZ_ENTRA)
    pintar
    pintar_luz
    pintar_maquina
  end

  def pintar
    moviendo = (@fase == :llega || @fase == :sale)
    izq = @x.round
    der = izq + @ancho
    v_izq = [izq, OstTren::X_IZQ].max
    v_der = [der, OstTren::X_DER].min
    if v_der <= v_izq
      @spr.visible = false
      return
    end
    @spr.visible = true
    @spr.src_rect = Rect.new(v_izq - izq, OstTren::PEGAR, v_der - v_izq, OstTren::ALTO - OstTren::PEGAR)
    @spr.x = v_izq - @map.display_x / @sub
    @spr.y = OstTren::Y - @map.display_y / @suby
    @spr.y += 1 if moviendo && (@t / OstTren::CADA) % 2 == 1
  end

  def cerca_de_la_maquina?
    return false if !$game_player
    return ($game_player.x - OstTren::MAQ_X).abs <= OstTren::MAQ_RADIO &&
           $game_player.y >= 6 && $game_player.y <= 9
  end

  # la maquina de llamar al tren: pulso de luz y, si estas cerca, el icono de accion
  def pintar_maquina
    libre = (@fase == :espera && !OstTren.llamado?)
    if @mluz
      @mluz.opacity = libre ? (150 + 70 * Math.sin(@t / 20.0)).round : 0
      @mluz.x = (OstTren::MAQ_LUZ_X - @bmp_mluz.width / 2) - @map.display_x / @sub
      @mluz.y = (OstTren::MAQ_LUZ_Y - @bmp_mluz.height / 2) - @map.display_y / @suby
    end
    if @icono
      hablando = (($game_temp.message_window_showing) rescue false)
      quiere = libre && !hablando && cerca_de_la_maquina?
      @icono_op += quiere ? 36 : -36
      @icono_op = [[@icono_op, 0].max, 255].min
      @icono.opacity = @icono_op
      @icono.x = (OstTren::MAQ_ICONO_X - @bmp_icono.width / 2) - @map.display_x / @sub
      @icono.y = (OstTren::MAQ_ICONO_Y + (3 * Math.sin(@t / 8.0)).round) - @map.display_y / @suby
    end
  end

  # la luz de entrada: se enciende al parar el tren, late suave y se apaga al arrancar
  def pintar_luz
    return if !@luces || @luces.empty?
    if @fase != :parado
      @luces.each { |l| l.opacity = 0 }
      return
    end
    encendido = [@tf.to_f / OstTren::LUZ_ENTRA, 1.0].min
    pulso = 200 + 55 * Math.sin(@t / 14.0)
    @luces.each_with_index do |l, i|
      l.opacity = (pulso * encendido).round
      l.x = (OstTren::X_PARADA + OstTren::LUZ_DX[i] - @bmp_luz.width / 2) - @map.display_x / @sub
      l.y = OstTren::LUZ_Y - @map.display_y / @suby
    end
  end
end

EventHandlers.add(:on_new_spriteset_map, :ostinato_tren_metro,
  proc { |spriteset, viewport|
    mapa = spriteset.map
    next if !OstTren.activo?(mapa.map_id)
    spriteset.addUserSprite(OstTrenMetro.new(viewport, mapa))
  }
)
