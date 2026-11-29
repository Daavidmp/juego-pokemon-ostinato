#===============================================================================
# Pokemon Ostinato - Info del ataque al elegirlo (diseno "C6 / D2" de Claude
# Design, tablero AtaqueInfoC6D2)
#
#   Mientras eliges ataque, a la derecha de tu ficha sale una banda con el
#   mismo corte inclinado que la ficha y el degradado del color del tipo
#   (Graphics/UI/Ostinato/Combate/ataque_info/TIPO.png, de banda_ataque.py):
#   el nombre del ataque con el icono clasico de su clase al lado (fisico,
#   especial o estado: Graphics/UI/category.png), la descripcion debajo y la
#   potencia y la precision en grande a la derecha. Cambia con cada ataque.
#   Medidas del diseno: banda en (456, 922), 760 x 121.
#===============================================================================
module OstInfoAtaque
  X = 456
  Y = 922
  ANCHO = 760
  ALTO = 121
  MARGEN = 12          # el de la sombra en los PNG
  RAYA = "\342\200\224"   # la raya de "sin potencia"

  # la Y la quita y la pone (y Escape la quita si esta puesta); se recuerda
  # durante la partida
  def self.oculta; return !!@oculta; end
  def self.oculta=(v); @oculta = v; end

  def self.datos(move, battler)
    gd = GameData::Move.get(move.id) rescue nil
    tipo = OstCombate.tipo_id(move.display_type(battler)) rescue "NORMAL"
    cat = (move.respond_to?(:display_category) ? move.display_category(battler) : nil) rescue nil
    cat = (gd ? gd.category : 2) if cat.nil?
    pot = (move.display_damage(battler) rescue (gd ? gd.power : 0)).to_i
    pre = (move.display_accuracy(battler) rescue (gd ? gd.accuracy : 0)).to_i
    return {
      :nombre => move.name.to_s,
      :tipo   => tipo,
      :cat    => cat.to_i.clamp(0, 2),
      :pot    => (cat.to_i == 2 || pot <= 1) ? RAYA : pot.to_s,
      :pre    => (pre <= 0) ? RAYA : pre.to_s,
      :desc   => (gd ? gd.description.to_s : "")
    }
  end
end

class Battle::Scene::FightMenu
  alias ostinfoatq_initialize initialize
  def initialize(viewport, z)
    ostinfoatq_initialize(viewport, z)
    return if !@ost
    @ostAtqFondo = Sprite.new(viewport)
    @ostAtqFondo.x = OstInfoAtaque::X - OstInfoAtaque::MARGEN
    @ostAtqFondo.y = OstInfoAtaque::Y - OstInfoAtaque::MARGEN
    addSprite("infoAtqFondo", @ostAtqFondo)
    @ostAtqTexto = Sprite.new(viewport)
    @ostAtqTexto.bitmap = Bitmap.new(OstInfoAtaque::ANCHO, OstInfoAtaque::ALTO)
    @ostAtqTexto.x = OstInfoAtaque::X
    @ostAtqTexto.y = OstInfoAtaque::Y
    addSprite("infoAtqTexto", @ostAtqTexto)
    @ostAtqCat = Sprite.new(viewport)
    @ostAtqCat.bitmap = (Bitmap.new("Graphics/UI/category") rescue nil)
    addSprite("infoAtqCat", @ostAtqCat)
    self.z = z
  end

  def ost_y_barra; return @ostY; end
  def ost_info_puesta?; return @ost && !OstInfoAtaque.oculta; end

  def ost_info_poner(v)
    OstInfoAtaque.oculta = !v
    ost_info_ataque
  end

  alias ostinfoatq_z_set z=
  def z=(value)
    ostinfoatq_z_set(value)
    return if !@ost || !@ostAtqFondo
    @ostAtqFondo.z = value + 1
    @ostAtqTexto.z = value + 2
    @ostAtqCat.z = value + 3
  end

  alias ostinfoatq_dispose dispose
  def dispose
    [@ostAtqTexto, @ostAtqCat].each { |s| s.bitmap.dispose if s && !s.disposed? && s.bitmap }
    ostinfoatq_dispose
  end

  alias ostinfoatq_refreshSelection refreshSelection
  def refreshSelection
    ostinfoatq_refreshSelection
    ost_info_ataque if @ost
  end

  alias ostinfoatq_refreshButtonNames refreshButtonNames
  def refreshButtonNames
    ostinfoatq_refreshButtonNames
    ost_info_ataque if @ost
  end

  # pinta la banda del ataque elegido
  def ost_info_ataque
    return if !@ostAtqTexto || @ostAtqTexto.disposed?
    b = @ostAtqTexto.bitmap
    b.clear
    m = (@battler) ? @battler.moves[@index] : nil
    hay = !!(m && m.id)
    ver = hay && !OstInfoAtaque.oculta
    ["infoAtqFondo", "infoAtqTexto", "infoAtqCat"].each do |k|
      @visibility[k] = ver
      @sprites[k].visible = @visible && ver if @sprites[k]
    end
    return if !hay
    d = OstInfoAtaque.datos(m, @battler)
    @ostAtqFondo.bitmap = OstCombate.bmp("ataque_info/" + d[:tipo])
    blanco = Color.new(255, 255, 255)
    # el nombre (34 px, base 48,6) con su sombrita (text-shadow 0 2px)
    OstCombate.letra_css(b, OstCombate::F_TITULO, 34)
    OstCombate.escribe_css(b, 76, 50.6, d[:nombre], 0, 400, Color.new(0, 0, 0, 115))
    OstCombate.escribe_css(b, 76, 48.6, d[:nombre], 0, 400, blanco)
    ancho_nombre = b.text_size(d[:nombre]).width
    # el icono de la clase, a x1 (64 x 28), detras del nombre
    if @ostAtqCat.bitmap
      @ostAtqCat.src_rect.set(0, d[:cat] * 28, 64, 28)
      @ostAtqCat.x = OstInfoAtaque::X + [290, 76 + ancho_nombre + 16].max
      @ostAtqCat.y = OstInfoAtaque::Y + 23
    end
    # la descripcion (20 px, linea de 25), dos lineas como mucho
    OstCombate.letra_css(b, OstInfo::F500, 20)
    lineas = OstInfo.lineas(b, d[:desc], 400, 2)
    lineas.each_with_index do |l, i|
      OstCombate.escribe_css(b, 62, 82.5 + i * 25, l, 0, 420, Color.new(230, 230, 230))
    end
    # potencia y precision: numero de 46 px (base 59,4) y su etiqueta de 17 (base 87)
    [[d[:pot], "Potencia", 490], [d[:pre], "Precisi\303\263n", 590]].each do |num, et, x0|
      OstCombate.letra_css(b, OstCombate::F_TITULO, 46)
      OstCombate.escribe_css(b, x0, 59.4, num, 1, 100, blanco)
      OstCombate.letra_css(b, OstCombate::F_ETIQUETA, 17)
      OstCombate.escribe_css(b, x0, 87, et, 1, 100, Color.new(207, 207, 207))
    end
  end
end
