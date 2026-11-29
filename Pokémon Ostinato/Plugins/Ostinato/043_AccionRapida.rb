#===============================================================================
# Pokemon Ostinato - La X del combate: accion rapida (maqueta "AccionRapida")
#
#   En la barra X del menu de comandos sale el ultimo objeto que has usado en
#   un combate (icono, nombre y cuantos te quedan) y con la X se vuelve a usar
#   sin abrir la Mochila: una Pocion, en el Pokemon que elige; una Poke Ball,
#   en el rival. Si todavia no has usado ninguno, o ya no te queda, pone
#   "Items" y la X abre la Mochila. El ultimo objeto se guarda en la partida,
#   asi que sigue ahi en el siguiente combate.
#   Teclas: Z (Input::ACTION), o la X del teclado en el primer Pokemon de
#   cada turno (en el segundo es "atras"); o pinchar la barra X.
#===============================================================================
class PokemonGlobalMetadata
  attr_accessor :ost_ultimo_objeto
end

module OstRapida
  USOS = [1, 3, 4, 5]   # los que se pueden usar sin elegir nada mas

  def self.objeto
    it = ($PokemonGlobal.ost_ultimo_objeto rescue nil)
    return nil if !it || !GameData::Item.exists?(it)
    return nil if !$bag || !$bag.has?(it)
    return nil if !USOS.include?(GameData::Item.get(it).battle_use)
    return it
  end
end

class Battle
  alias ostrap_pbRegisterItem pbRegisterItem
  def pbRegisterItem(idxBattler, item, idxTarget = nil, idxMove = nil)
    ret = ostrap_pbRegisterItem(idxBattler, item, idxTarget, idxMove)
    if ret && pbOwnedByPlayer?(idxBattler) && $PokemonGlobal
      $PokemonGlobal.ost_ultimo_objeto = (GameData::Item.get(item).id rescue item)
    end
    return ret
  end
end

#-------------------------------------------------------------------------------
# La barra X: lo que lleva dentro y su zona para el raton
#-------------------------------------------------------------------------------
class Battle::Scene::CommandMenu
  X_CAJA = [1746, 470, 184, 42]       # x, y, ancho, alto (pantalla)

  alias ostrap_initialize initialize
  def initialize(viewport, z)
    ostrap_initialize(viewport, z)
    return if !@ost
    @ostXTexto = Sprite.new(viewport)
    @ostXTexto.bitmap = Bitmap.new(X_CAJA[2], X_CAJA[3])
    @ostXTexto.x = X_CAJA[0]
    @ostXTexto.y = X_CAJA[1]
    addSprite("xTexto", @ostXTexto)
    @ostXIcono = Sprite.new(viewport)
    addSprite("xIcono", @ostXIcono)
    @ostZonaX = Sprite.new(viewport)
    @ostZonaX.bitmap = Bitmap.new(244, 46)
    @ostZonaX.x = 1676
    @ostZonaX.y = 466
    @ostZonaX.opacity = 0
    addSprite("zonaX", @ostZonaX)
    self.z = z
    ost_dibujar_x
  end

  def ost_zona_x; return @ostZonaX; end

  alias ostrap_z_set z=
  def z=(value)
    ostrap_z_set(value)
    return if !@ost
    @ostXTexto.z = value + 2 if @ostXTexto
    @ostXIcono.z = value + 2 if @ostXIcono
  end

  alias ostrap_dispose dispose
  def dispose
    [@ostXTexto, @ostZonaX].each { |s| s.bitmap.dispose if s && !s.disposed? && s.bitmap }
    @ostXIconoBmp&.dispose
    ostrap_dispose
  end

  alias ostrap_refresh refresh
  def refresh
    ostrap_refresh
    ost_dibujar_x if @ost
  end

  # Icono de 36 px, nombre (23) y cuantos quedan (19, gris), como en la maqueta
  def ost_dibujar_x
    return if !@ostXTexto || @ostXTexto.disposed?
    b = @ostXTexto.bitmap
    b.clear
    it = OstRapida.objeto
    @ostXIconoBmp&.dispose
    @ostXIconoBmp = nil
    @ostXIcono.bitmap = nil
    if !it
      # igual que el "Info" de la barra Y (xy.png): mayusculas de 20 px, desde
      # x 1760 y con la base 60 px por encima de la suya (y 499)
      OstCombate.letra(b, OstCombate::F_TITULO, 20)
      OstCombate.escribe(b, 1760 - X_CAJA[0], 499 - X_CAJA[1], _INTL("Items"), 0, X_CAJA[2], Color.new(35, 35, 35))
      return
    end
    begin
      @ostXIconoBmp = AnimatedBitmap.new(GameData::Item.icon_filename(it))
      bm = @ostXIconoBmp.bitmap
      @ostXIcono.bitmap = bm
      k = 36.0 / [bm.width, bm.height].max
      @ostXIcono.zoom_x = @ostXIcono.zoom_y = k
      @ostXIconoX0 = X_CAJA[0] + ((36 - bm.width * k) / 2).round
      @ostXIcono.x = @ostXIconoX0
      @ostXIcono.y = X_CAJA[1] + 3 + ((36 - bm.height * k) / 2).round
    rescue
    end
    OstCombate.letra(b, OstCombate::F_TITULO, 23 * 0.7)
    OstCombate.escribe(b, 42, 30, GameData::Item.get(it).name, 0, 110, Color.new(35, 35, 35))
    OstCombate.letra(b, OstCombate::F_TITULO, 19 * 0.7)
    n = $bag.quantity(it) rescue 0
    OstCombate.escribe(b, 0, 29, "\303\227#{n}", 2, X_CAJA[2] - 14, Color.new(106, 106, 114))
  end
end

#-------------------------------------------------------------------------------
# La escena: la X en el menu de comandos y el uso sin abrir la Mochila
#-------------------------------------------------------------------------------
class Battle::Scene
  def ost_x_pedida?(cw, estado, mode)
    return true if Input.trigger?(Input::ACTION)
    return true if mode == 0 && (Input.triggerex?(:X) rescue false)
    return false if !cw.respond_to?(:ost_zona_x) || !cw.ost_zona_x
    return !!(pbCheckMouseButtons([cw.ost_zona_x], estado) rescue false)
  end

  # devuelve el comando de la Mochila; si hay ultimo objeto, se usara directo
  def ost_accion_rapida
    @ost_rapido = OstRapida.objeto
    return 1
  end

  alias ostrap_pbItemMenu pbItemMenu
  def pbItemMenu(idxBattler, firstAction, &block)
    it = @ost_rapido
    @ost_rapido = nil
    return ostrap_pbItemMenu(idxBattler, firstAction, &block) if !it
    uso = GameData::Item.get(it).battle_use
    case uso
    when 1, 3   # en el Pokemon que elige
      yield it, uso, @battle.battlers[idxBattler].pokemonIndex, -1, self
    when 4      # Poke Balls: al rival (el primero que siga en pie)
      obj = @battle.allOtherSideBattlers(idxBattler).find { |b| b && !b.fainted? }
      yield it, uso, (obj ? obj.index : -1), -1, self
    when 5
      yield it, uso, idxBattler, -1, self
    else
      return ostrap_pbItemMenu(idxBattler, firstAction, &block)
    end
  end
end
