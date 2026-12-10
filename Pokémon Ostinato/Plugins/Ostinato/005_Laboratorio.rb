#===============================================================================
# Pokemon Ostinato - Escena del laboratorio
#
#   Va justo despues de la cinematica y del aviso de auriculares, en el hueco
#   donde los juegos de Pokemon ponen al profesor Oak. Aqui sale la Profesora
#   Arce, con el cuadro de dialogo que ha disenado el usuario.
#
#   Sobre las medidas: los graficos de la escena estan hechos a 1920x1080. El
#   Sprite_Resizer redefine x=, y= y zoom_x= para multiplicarlos por el factor
#   del bufer, asi que aqui todo se pasa a medidas NOMINALES dividiendo por
#   1920 y multiplicando por Graphics.width. Resultado: 1:1 en pantalla.
#   src_rect NO lo toca el resizer, asi que va en pixeles del bitmap.
#===============================================================================
module OstinatoLab
  DIR   = "Graphics/Titles/"
  ART_W = 1920.0            # medida real para la que estan hechos los graficos
  ART_H = 1080.0
  BGM   = "Cozy Laboratory" # Audio/BGM/Cozy Laboratory.mp3

  # Que acompana a cada EscTxtNN.png: [retrato de la derecha, sale Mudkip]
  K = "EscKaia.png"
  L = "EscLira.png"
  # Arce lleva la misma cara toda la escena, la de los dos ojos abiertos, que va
  # dentro de EscFondo.png. Los gestos (guino, rie, seria, parpadeo) estan
  # dibujados y guardados en CREDITOS\caras, pero no se usan.
  # Las frases largas se reparten solas en varias pantallas al generar los
  # graficos, asi que aqui hay mas entradas que frases hay en el guion.
  # El orden sale de _datos.txt del generador; si cambia el guion, hay que
  # copiarlo de alli otra vez.
  BEATS = [
    [nil, false], [nil, false], [nil, false], [nil, false],
    [nil, true],  [nil, true],  [nil, true],
    [nil, true],  [nil, true],  [nil, true],
    [nil, false],
    [K, false], [K, false], [K, false],
    [L, false], [L, false],
    [nil, false], [nil, false]
  ]

  # coordenadas en pixeles REALES (luego se pasan a nominales)
  # Contenedor de pergamino: el texto va alineado a la IZQUIERDA dentro del
  # hueco, como en el dibujo del usuario, no centrado.
  TXT_X   = 731             # misma vertical que el titulo, no sangrado
  TXT_Y   = 625
  TXT_W   = 692
  NOM_X   = 731             # el nombre lo dibujo el usuario dentro del cuadro
  NOM_Y   = 588             # bajado para que titulo + texto queden centrados
  # La hoja de la esquina de abajo a la derecha. Va suelta para poder moverla:
  # es la senal de "pulsa para seguir".
  HOJA_X  = 1397
  HOJA_Y  = 696
  # Mudkip: EscMudkip.png es una rejilla de fotogramas ya ampliados (el motor
  # tiene smoothScaling, asi que ampliarlos aqui los dejaria borrosos).
  # src_rect NO lo toca el Sprite_Resizer, asi que va en pixeles del bitmap.
  MUD_FW   = 176
  MUD_FH   = 196
  MUD_COLS = 10
  MUD_N    = 76             # fotogramas distintos de la animacion
  MUD_CADA = 2              # ticks de juego por fotograma
  MUD_X    = 877
  MUD_Y    = 626            # subido 206 px: la banda empieza en y 870
  BASE_X   = 837            # la plataforma, centrada bajo el
  BASE_Y   = 782

  ESCRIBE = 37.0            # pixeles de texto revelados por fotograma

  def self.gw
    begin; return Graphics.width; rescue; return 682; end
  end

  def self.gh
    begin; return Graphics.height; rescue; return 384; end
  end

  def self.bmp(path)
    begin
      return Bitmap.new(path)
    rescue
      return nil
    end
  end

  def self.soltar(s)
    return if !s || s.disposed?
    b = s.bitmap
    s.dispose
    b.dispose if b && !b.disposed?
  end

  def self.swap(s, nb)
    return if !nb
    v = s.bitmap
    s.bitmap = nb
    v.dispose if v && !v.disposed?
  end

  def self.disponible?
    b = bmp(DIR + "EscFondo.png")
    return false if !b
    b.dispose
    return true
  end

  # Un fotograma de juego. La tira y Mudkip se mueven aqui dentro para que
  # sigan en todas las esperas: mientras se escribe, mientras se espera a que
  # pulses y durante los fundidos. Van por RELOJ, no por vueltas del bucle.
  def self.tick
    mover_tira
    mover_mudkip
    Graphics.update
    Input.update
  end

  #-----------------------------------------------------------------------------
  # La tira de Pokemon (2026-12-07): una imagen muy larga (EscTira0..N, trozos
  # de 2048 de ancho a 1080 de alto, medidas en EscTira.txt) que pasa de
  # derecha a izquierda detras de Arce mientras habla de los Pokemon.
  #-----------------------------------------------------------------------------
  # Se mueve por FOTOGRAMAS, en pasos enteros iguales: por reloj salian pasos
  # de 5 y 6 px mezclados y se veian tirones. El juego va a 40 fps.
  TIRA_PASO  = 5            # px de 1920 por fotograma (200 px/s)
  TIRA_PRISA = 24           # si hiciera falta acabar deprisa

  def self.tira_crear(vp, e)
    @tira = []
    datos = File.read(DIR + "EscTira.txt").split rescue nil
    return if !datos
    @tira_w = datos[0].to_i
    trozo = datos[1].to_i
    datos[2].to_i.times do |i|
      s = Sprite.new(vp)
      s.z = 11
      s.bitmap = bmp(DIR + "EscTira#{i}.png")
      s.zoom_x = e
      s.zoom_y = e
      s.opacity = 0
      @tira.push([s, i * trozo])
    end
    @tira_e = e
    @tira_x = 0
    @tira_mueve = false
    @tira_vel = TIRA_PASO
  end

  def self.tira_fin?
    return true if !@tira || @tira.empty?
    return @tira_x >= @tira_w - ART_W
  end

  def self.mover_tira
    return if !@tira || @tira.empty?
    if @tira_mueve
      @tira_x += @tira_vel
      @tira_x = (@tira_w - ART_W).to_i if @tira_x > @tira_w - ART_W
    end
    @tira.each do |s, x0|
      next if s.disposed?
      s.x = ((x0 - @tira_x) * @tira_e).round
      # solo se dibujan los trozos que estan en pantalla
      s.visible = (x0 - @tira_x < ART_W) && (x0 + s.bitmap.width - @tira_x > 0)
    end
  end

  def self.tira_opacidad(o)
    return if !@tira
    @tira.each { |s, x0| s.opacity = o if !s.disposed? }
  end

  def self.tira_soltar
    (@tira || []).each { |s, x0| soltar(s) }
    @tira = nil
  end

  #-----------------------------------------------------------------------------
  # Mudkip en el rio (2026-12-07): da dos vueltas nadando, salta a la piedra y
  # se queda respirando. Frames en EscMud/ (sacados de dos hojas de Firefly);
  # EscMud/ruta.txt dice, a 30 fps, que frame va y donde (en 1920).
  #-----------------------------------------------------------------------------

  def self.mud_crear(vp, e)
    @mud_ruta = []
    @mud_bmp = {}
    @mud_aterriza = 0
    @mud_bucle = 0
    lineas = File.read(DIR + "EscMud/ruta.txt").split("\n") rescue []
    lineas.each do |l|
      c = l.split
      next if c.length < 2
      if c[0] == "ATERRIZA"
        @mud_aterriza = c[1].to_i
      elsif c[0] == "BUCLE"
        @mud_bucle = c[1].to_i
      else
        @mud_ruta.push([c[0], c[1].to_i, c[2].to_i])
        @mud_bmp[c[0]] ||= bmp(DIR + "EscMud/" + c[0] + ".png") if c[0] != "-"
      end
    end
    @mud = Sprite.new(vp)
    @mud.z = 13
    @mud.zoom_x = e
    @mud.zoom_y = e
    @mud.opacity = 0
    @mud_e = e
    @mud_t0 = nil
  end

  def self.mud_empezar
    @mud_t0 = 0
    @mud.opacity = 255 if @mud
  end

  def self.mud_indice
    return 0 if !@mud_t0
    i = @mud_t0
    n = @mud_ruta.length
    if i >= n && n > @mud_bucle
      i = @mud_bucle + (i - @mud_bucle) % (n - @mud_bucle)
    end
    return i
  end

  def self.mud_aterrizado?
    return true if !@mud_ruta || @mud_ruta.empty?
    return mud_indice >= @mud_aterriza
  end

  def self.mover_mudkip
    return if !@mud || @mud.disposed? || !@mud_t0 || @mud_ruta.empty?
    paso = @mud_ruta[[mud_indice, @mud_ruta.length - 1].min]
    @mud_t0 += 1          # la ruta esta hecha a 40 fps, uno por fotograma
    b = @mud_bmp[paso[0]]
    if b
      @mud.bitmap = b if @mud.bitmap != b
      @mud.visible = true
      @mud.x = (paso[1] * @mud_e).round
      @mud.y = (paso[2] * @mud_e).round
    else
      @mud.visible = false
    end
  end

  def self.mud_soltar
    if @mud && !@mud.disposed?
      @mud.bitmap = nil
      @mud.dispose
    end
    (@mud_bmp || {}).each_value { |b| b.dispose if b && !b.disposed? }
    @mud = nil
    @mud_bmp = nil
    @mud_t0 = nil
  end

  #-----------------------------------------------------------------------------
  # Desde el 2026-12-07 la escena habla con LA BANDA de las demas escenas
  # (046_DialogoBanda): Arce sale como retrato delante de la banda, abajo a la
  # izquierda (DlgProfesora, como en el laboratorio del mapa), y el fondo es el
  # laboratorio en pixel art SIN ella. Mudkip va mas arriba para que la banda
  # no lo tape. Lo de antes (pergamino EscCuadroL) esta en
  # %LOCALAPPDATA%\rmxp_motor\copias\arce_cuadro_*.
  # EscArceRet = arce_normal recortado a la escala del fondo viejo (0,9): se
  # pinta a tamano real, sin el zoom de los retratos de la banda (borroso).
  ARTES_BANDA = { "izq" => ["EscArceRet.png", 40, 465, "DlgNomArce"] }

  # La banda de OstDlg, pero cada fotograma pasa por el tick de esta escena
  # para que Mudkip siga moviendose mientras se escribe y se espera.
  # (046 se carga despues que este archivo, asi que la clase se hace al usarla)
  def self.banda_lab
    return @banda_lab if @banda_lab
    @banda_lab = Class.new(OstDlg::Banda) do
      def tick
        @f += 1
        animar
        OstinatoLab.tick
      end

      def animar
        super
        @ret.each_value do |r|
          r[:sp].zoom_x /= OstDlg::RET_ZOOM
          r[:sp].zoom_y /= OstDlg::RET_ZOOM
        end
      end

      # Como frase de OstDlg::Banda, pero sin pulsar: se escribe y espera a que
      # el bloque "listo" diga que ya toca la siguiente (la tira manda).
      def decir_solo(paso, &listo)
        fuente = OstDlg.texto_bitmap(paso[4])
        @texto.color = Color.new(0, 0, 0, 0)
        begin
          r = retrato("izq")
          if r && @quien != "izq"
            r[:meta] = 1.0
            @quien = "izq"
          end
          @llena_meta = 0.0
          @marca_meta = 0.0
          @txt_x = OstDlg::TXT_X_RET
          cambia = paso[5] != @nombre_actual
          poner_nombre(nil) if cambia
          ancho = fuente.width
          alto = fuente.height
          lienzo = Bitmap.new(ancho, alto)
          OstDlg.swap(@texto, lienzo)
          @flecha_meta = 0.0
          @abre_meta = 1.0
          hasta(30) { @abre >= 1.0 && (!r || r[:k] >= 0.6) }
          poner_nombre(paso[5]) if cambia
          @habla = true
          anchos = OstDlg.anchos_lineas(paso[4])
          total = OstDlg.total_escritura(anchos)
          cabeza = 0.0
          while cabeza < total
            cabeza += OstDlg::ESCRIBE * 1.4
            OstDlg.escribir(lienzo, fuente, anchos, cabeza)
            tick
          end
          lienzo.clear
          lienzo.blt(0, 0, fuente, fuente.rect)
          @habla = false
          tick until listo.call
        ensure
          fuente.dispose if fuente && !fuente.disposed?
        end
      end

      def decir(paso)
        fuente = OstDlg.texto_bitmap(paso[4])
        @texto.color = Color.new(0, 0, 0, 0)
        begin
          frase(paso, fuente)
        ensure
          fuente.dispose if fuente && !fuente.disposed?
        end
      end
    end
    return @banda_lab
  end

  # El guion de la escena: frases (codigos del guion maestro) y cambios.
  GUION = [
    [:t, "EscTxt00"], [:t, "EscTxt01"],
    [:tira],
    [:solo, "EscTxt02"], [:solo, "EscMun00"], [:solo, "EscMun01"], [:solo, "EscMun02"],
    [:solo, "EscTxt03"], [:solo, "EscMun03"], [:solo, "EscMun04"],
    [:rio],
    [:mud, "EscRio00", 0.45], [:mud, "EscRio01", 1.0],
    [:t, "EscTxt04"], [:t, "EscTxt05"], [:t, "EscTxt06"],
    [:lab],
    [:t, "EscTxt07"], [:t, "EscTxt08"], [:t, "EscTxt09"], [:t, "EscTxt10"],
    [:ret, "EscKaia.png"], [:t, "EscTxt11"], [:t, "EscTxt12"], [:t, "EscTxt13"],
    [:ret, "EscLira.png"], [:t, "EscTxt14"], [:t, "EscTxt15"],
    [:ret, nil], [:t, "EscTxt16"], [:t, "EscTxt17"]
  ]

  def self.fundir(paso)
    o = 0
    while o < 255
      o += paso
      o = 255 if o > 255
      yield o
      tick
    end
  end

  def self.run
    return if !disponible?
    # Va siempre a 1920x1080, que es para lo que estan dibujadas las piezas:
    # si se lanza desde otro sitio a la resolucion del mapa, se veia borrosa.
    if gw < ART_W && defined?(OstinatoHD) && !@subiendo
      @subiendo = true
      begin
        return OstinatoHD.con { run }
      ensure
        @subiendo = false
      end
    end

    e = gw.to_f / ART_W            # real -> nominal
    vp = Viewport.new(0, 0, gw, gh)
    vp.z = 99999

    fondo = Sprite.new(vp)
    fondo.z = 10
    fondo.bitmap = bmp(DIR + "EscFondo.png")
    fondo.zoom_x = e
    fondo.zoom_y = e

    rio = Sprite.new(vp)
    rio.z = 12
    rio.bitmap = bmp(DIR + "EscRio.png")
    rio.zoom_x = e
    rio.zoom_y = e
    rio.opacity = 0

    tira_crear(vp, e)
    mud_crear(vp, e)

    negro = Sprite.new(vp)
    negro.z = 900
    negro.bitmap = Bitmap.new(gw, gh)
    negro.bitmap.fill_rect(0, 0, gw, gh, Color.new(0, 0, 0))

    banda = nil
    retrato = nil
    k_solo = 0
    # Todo lo grande se carga AQUI, con la pantalla en negro, y se suelta al
    # final: cargar o soltar un PNG de 1920 a mitad de escena da un tiron.
    retratos = {}
    GUION.each { |q| retratos[q[1]] ||= bmp(DIR + q[1]) if q[0] == :ret && q[1] }
    begin; GC.start; rescue; end
    retActual = nil
    begin
      begin
        pbBGMPlay(BGM)
      rescue
      end

      # entra desde negro
      fundir(10) { |o| negro.opacity = 255 - o }

      banda = banda_lab.new(ARTES_BANDA)
      banda.crear
      # Kaia y Lira van DETRAS de la banda (si no, tapaban el final de la
      # frase): en su viewport, por debajo de la banda (z 10).
      retrato = Sprite.new(banda.instance_variable_get(:@vp))
      retrato.z = 5
      retrato.zoom_x = e
      retrato.zoom_y = e
      retrato.opacity = 0

      GUION.each do |paso|
        case paso[0]
        when :t
          OstDlg.banda_guion([[paso[1], "izq"]]).each do |p|
            banda.decir(p) if p[0] == :frase
          end
        when :solo
          # sin pulsar: cada frase dura lo mismo, repartidas a lo largo de la tira
          n_solo = GUION.count { |q| q[0] == :solo }
          k_solo += 1
          meta = (@tira_w - ART_W) * k_solo / n_solo
          OstDlg.banda_guion([[paso[1], "izq"]]).each do |p|
            banda.decir_solo(p) { @tira_x >= meta } if p[0] == :frase
          end
        when :tira
          @tira_x = 0
          fundir(12) { |o| tira_opacidad(o) }
          fondo.visible = false
          @tira_mueve = true
        when :rio
          # la tira acaba su recorrido deprisa y se funde al rio
          @tira_vel = TIRA_PRISA
          tick until tira_fin?
          fondo.visible = true
          fundir(9) { |o| rio.opacity = o }
          tira_opacidad(0)
          mud_empezar
        when :mud
          # frases sin pulsar mientras Mudkip nada; la ultima espera a que
          # este en la piedra (y un momento mas) para el "Mira."
          parte = paso[2]
          OstDlg.banda_guion([[paso[1], "izq"]]).each do |p|
            next if p[0] != :frase
            banda.decir_solo(p) do
              parte >= 1.0 ? (mud_indice >= @mud_aterriza + 20) : (mud_indice >= (@mud_aterriza * parte).to_i)
            end
          end
        when :lab
          fundir(9) do |o|
            rio.opacity = 255 - o
            @mud.opacity = 255 - o if @mud
          end
          @mud.visible = false if @mud
          @mud_t0 = nil
          tira_opacidad(0)
          @tira.each { |s, x0| s.visible = false } if @tira
          @tira_mueve = false
        when :ret
          ret = paso[1]
          next if ret == retActual
          while retrato.opacity > 0
            retrato.opacity = retrato.opacity - 24
            tick
          end
          if ret
            retrato.bitmap = retratos[ret]
            fundir(20) { |o| retrato.opacity = o }
          end
          retActual = ret
        end
      end

      banda.cerrar
      # sale a negro, y la musica se va con ella
      begin
        pbBGMFade(0.8)
      rescue
      end
      fundir(6) { |o| negro.opacity = o }
    ensure
      banda.soltar if banda
      if retrato && !retrato.disposed?
        retrato.bitmap = nil
        retrato.dispose
      end
      retratos.each_value { |b| b.dispose if b && !b.disposed? }
      soltar(fondo); soltar(negro); soltar(rio)
      mud_soltar
      tira_soltar
      begin; vp.dispose; rescue; end
    end
  end
end
