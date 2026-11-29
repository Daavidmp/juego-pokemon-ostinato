#===============================================================================
# Pokemon Ostinato - Los mensajes del combate a todo el ancho (maqueta
# "MensajeAncho" de Claude Design)
#
#   La banda oscura ocupa todo el ancho abajo (y 930, 150 de alto,
#   rgba(0,0,0,.8) con su linea de luz arriba) y entra deslizandose desde
#   abajo. Mensaje y menu se van turnando: mientras hay mensaje, tus fichas
#   suben 150 por encima de la banda y los botones y la X/Y salen por la
#   derecha; al volver el menu, la banda baja y todo vuelve a su sitio.
#   El texto, a la izquierda (x 96) con la letra de los mensajes, y la
#   flechita de "sigue" a la derecha, botando.
#===============================================================================
module OstBanda
  Y        = 930          # borde de arriba de la banda
  ALTO     = 150
  SUBE     = 150          # lo que suben tus fichas con el mensaje
  TIEMPO   = 0.26         # segundos de cada transicion
  TEXTO_X  = 96           # donde empieza el texto
  BASE_1   = 1020         # linea base del texto con una sola linea
  FLECHA   = [1920 - 90 - 34, Y + 64]
  # de la esquina de la ventana de mensajes al principio del texto y a su
  # linea base (medido en una foto del juego)
  VENTANA  = [16, 52]
  LETRA    = 44           # tamano CSS del texto (Barlow SemiBold)
  LINEA    = 53           # alto de cada linea (1,2 x 44)

  # CSS "ease": cubic-bezier(.25, .1, .25, 1)
  def self.ease(t)
    return 0.0 if t <= 0
    return 1.0 if t >= 1
    u = t
    6.times do
      x = 0.75 * u * (1 - u)**2 + 0.75 * u**2 * (1 - u) + u**3
      dx = 0.75 * (1 - u)**2 + 2.25 * u**2
      break if dx.abs < 1e-6
      u -= (x - t) / dx
      u = [[u, 0.0].max, 1.0].min
    end
    return 0.3 * u * (1 - u)**2 + 3 * u**2 * (1 - u) + u**3
  end
end

#-------------------------------------------------------------------------------
# Las fichas: se les puede "subir" sin perder su sitio
#-------------------------------------------------------------------------------
class Battle::Scene::PokemonDataBox
  alias ostbanda_y_set y=
  def y=(value)
    @ost_y0 = value
    ostbanda_y_set(value - (@ost_sube || 0))
  end

  def ost_sube=(v)
    v = v.round
    return if v == (@ost_sube || 0)
    @ost_sube = v
    self.y = @ost_y0 if @ost_y0
  end
end

#-------------------------------------------------------------------------------
# Los botones y la X/Y: salen por la derecha al llegar un mensaje y vuelven
#-------------------------------------------------------------------------------
class Battle::Scene::CommandMenu
  attr_accessor :ost_animar_ok

  def visible=(value)
    return super if !@ost
    antes = @visible
    super(value)
    if @ost_animar_ok && value && !antes
      @ost_anim = [:entra, System.uptime]
      ost_animar
    elsif @ost_animar_ok && !value && antes
      @ost_anim = [:sale, System.uptime]
      @sprites.each { |k, s| s.visible = !!@visibility[k] if s && !s.disposed? && !k.start_with?("zona") }
      ost_animar
    else
      @ost_anim = nil
      ost_colocar([0, 0, 0, 0], 0, 255, 255)
    end
  end

  def ost_colocar(offs, off_xy, opac_b, opac_xy)
    return if !@ostFondo
    4.times do |i|
      cx = ost_centro(i)[0]
      [@ostFondo[i], @ostIcono[i], @ostLetras[i]].each do |s|
        next if !s || s.disposed?
        s.x = cx + offs[i]
        s.opacity = opac_b
      end
    end
    if @ostXY && !@ostXY.disposed?
      @ostXY.x = 1676 + off_xy
      @ostXY.opacity = opac_xy
    end
    # lo que va dentro de la X (043), con su barra
    if @ostXTexto && !@ostXTexto.disposed?
      @ostXTexto.x = 1746 + off_xy
      @ostXTexto.opacity = opac_xy
    end
    if @ostXIcono && !@ostXIcono.disposed?
      @ostXIcono.x = (@ostXIconoX0 || @ostXIcono.x) + off_xy
      @ostXIcono.opacity = opac_xy
    end
  end

  # lo llama la escena cada fotograma
  def ost_animar
    return if !@ost_anim
    modo, t0 = @ost_anim
    t = System.uptime - t0
    sale = (modo == :sale)
    offs = Array.new(4) do |i|
      e = OstBanda.ease((t - i * 0.03) / OstBanda::TIEMPO)
      (sale ? e : 1 - e) * 440
    end
    e = OstBanda.ease(t / OstBanda::TIEMPO)
    op = ((sale ? 1 - e : e) * 255).round
    ost_colocar(offs.map(&:round), ((sale ? e : 1 - e) * 260).round, op, op)
    return if t < OstBanda::TIEMPO + 0.1
    @ost_anim = nil
    if sale
      @sprites.each { |_k, s| s.visible = false if s && !s.disposed? }
    end
    ost_colocar([0, 0, 0, 0], 0, 255, 255)
  end
end

#-------------------------------------------------------------------------------
# La escena: la banda nueva, el texto y la flechita, y quien se mueve con ella
#-------------------------------------------------------------------------------
class Battle::Scene
  alias ostbanda_pbInitSprites pbInitSprites
  def pbInitSprites
    ostbanda_pbInitSprites
    return if !OstCombate.activo?
    @ost_banda = 0.0
    @ost_banda_meta = 0.0
    @ost_banda_t = System.uptime
    box = @sprites["messageBox"]
    if box
      box.setBitmap(OstCombate::DIR + "banda_ancha")
      box.x = 0
      box.y = OstBanda::Y + 160
    end
    w = @sprites["messageWindow"]
    if w
      # el texto, a la izquierda de la banda (los margenes de la ventana: VENTANA)
      w.x = OstBanda::TEXTO_X - OstBanda::VENTANA[0]
      w.y = OstBanda::BASE_1 - OstBanda::VENTANA[1]
      w.width = 1920 - w.x - 160
      w.height = 150
      w.instance_variable_set(:@ost_sitio, [w.x, w.y, w.width, w.height])
      w.lineHeight = OstBanda::LINEA if w.respond_to?(:lineHeight=)
      # la letra del diseno (44) y, si el mensaje ocupa dos lineas, centrado
      # en la banda (sube media linea)
      def w.setText(value)
        if self.contents && !self.contents.disposed?
          OstCombate.letra(self.contents, OstCombate::F_ETIQUETA, OstBanda::LETRA * 0.7)
          plano = value.to_s.gsub(/<[^>]*>/, "")
          @ost_dos = plano.include?("\n") ||
                     self.contents.text_size(plano).width > self.width - 2 * OstBanda::VENTANA[0] - 8
        end
        @oldfont = nil
        super
      end
      def w.ost_dos?; return !!@ost_dos; end
      # la flecha de "sigue": la de la maqueta, quieta a la derecha y botando
      def w.moveCursor
        super
        @pausesprite.opacity = 0 if @pausesprite && !@pausesprite.disposed?
      end
      def w.ost_pausa?
        return false if !@pausesprite || @pausesprite.disposed?
        return @pausesprite.visible && self.visible
      end
    end
    fl = Sprite.new(@viewport)
    fl.bitmap = Bitmap.new(OstCombate::DIR + "flecha_mensaje")
    fl.x = OstBanda::FLECHA[0]
    fl.z = (box ? box.z : 195) + 10
    fl.visible = false
    @sprites["ostFlechaMensaje"] = fl
  end

  alias ostbanda_pbShowWindow pbShowWindow
  def pbShowWindow(windowType)
    cw = @sprites["commandWindow"]
    if OstCombate.activo? && cw.respond_to?(:ost_animar_ok=)
      # solo se anima al ir de la banda al menu o del menu a la banda
      cw.ost_animar_ok = (windowType == MESSAGE_BOX) || (@ost_ventana == MESSAGE_BOX)
    end
    ostbanda_pbShowWindow(windowType)
    @ost_ventana = windowType
    return if !OstCombate.activo? || @ost_banda.nil?
    @ost_banda_meta = (windowType == MESSAGE_BOX) ? 1.0 : 0.0
    ost_animar_banda
  end

  alias ostbanda_pbFrameUpdate pbFrameUpdate
  def pbFrameUpdate(cw = nil)
    ostbanda_pbFrameUpdate(cw)
    return if !OstCombate.activo? || @ost_banda.nil?
    ost_animar_banda
    c = @sprites["commandWindow"]
    c.ost_animar if c.respond_to?(:ost_animar)
  end

  def ost_animar_banda
    ahora = System.uptime
    dt = ahora - (@ost_banda_t || ahora)
    @ost_banda_t = ahora
    paso = dt / OstBanda::TIEMPO
    if @ost_banda < @ost_banda_meta
      @ost_banda = [@ost_banda + paso, @ost_banda_meta].min
    elsif @ost_banda > @ost_banda_meta
      @ost_banda = [@ost_banda - paso, @ost_banda_meta].max
    end
    e = OstBanda.ease(@ost_banda)
    baja = (160 * (1 - e)).round
    box = @sprites["messageBox"]
    if box && !box.disposed?
      box.y = OstBanda::Y + baja
      box.visible = @ost_banda > 0
    end
    w = @sprites["messageWindow"]
    if w && !w.disposed?
      s = w.instance_variable_get(:@ost_sitio)
      dos = (w.respond_to?(:ost_dos?) && w.ost_dos?) ? OstBanda::LINEA / 2 : 0
      w.y = s[1] + baja - dos if s
    end
    fl = @sprites["ostFlechaMensaje"]
    if fl && !fl.disposed?
      bote = (Math.sin(ahora * 2 * Math::PI / 0.9 - Math::PI / 2) + 1) * 3
      fl.y = OstBanda::FLECHA[1] + baja + bote.round
      fl.visible = (w.respond_to?(:ost_pausa?) && w.ost_pausa?) && @ost_banda > 0.99
    end
    # tus fichas suben por encima de la banda
    sube = OstBanda::SUBE * e
    @battle.battlers.each_with_index do |b, i|
      next if i.odd?
      db = @sprites["dataBox_#{i}"]
      db.ost_sube = sube if db && !db.disposed? && db.respond_to?(:ost_sube=)
    end
  end
end
