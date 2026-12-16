#===============================================================================
# Pokemon Ostinato - Subir escaleras (escalera del metro de Sonaja)
#-------------------------------------------------------------------------------
# En las casillas de escalon de los mapas de OstEscalera::MAPAS:
#   - Kaia (y quien la siga) anda algo mas despacio, como quien sube escalones;
#   - el sprite da un pequeno salto por cada escalon que pisa (2 por casilla,
#     igual que el dibujo: cada escalon mide media casilla).
# Los mapas se buscan por nombre (MapInfos), asi no depende del numero.
#===============================================================================
module OstEscalera
  # nombre del mapa => tramos de escalera [x0, y0, x1, y1] en casillas (incluidas)
  MAPAS = {
    "Escalera metro Sonaja" => [[3, 9, 6, 12], [15, 1, 18, 4], [28, 10, 31, 12]],
    "Metro Sonaja" => [[19, 2, 22, 5]]
  }
  LENTO  = 1.5   # el paso en la escalera tarda esto veces mas
  SALTO  = 3     # px que sube el sprite en cada escalon
  POR_CASILLA = 2

  @cache = {}

  def self.tramos(map_id)
    return @cache[map_id] if @cache.key?(map_id)
    nombre = (pbGetMapNameFromId(map_id) rescue "")
    @cache[map_id] = MAPAS[nombre]
  end

  def self.pisa?(ch, x = nil, y = nil)
    return false if !$game_map
    t = tramos($game_map.map_id)
    return false if !t
    x ||= ch.x
    y ||= ch.y
    t.any? { |r| x >= r[0] && x <= r[2] && y >= r[1] && y <= r[3] }
  end
end

class Game_Player < Game_Character
  alias ostesc_set_movement_type set_movement_type unless method_defined?(:ostesc_set_movement_type)

  def set_movement_type(type)
    ostesc_set_movement_type(type)
    if !@move_route_forcing && [:walking, :running].include?(type) && OstEscalera.pisa?(self)
      @move_time = @move_time * OstEscalera::LENTO
    end
  end
end

class Game_Character
  alias ostesc_screen_y screen_y unless method_defined?(:ostesc_screen_y)

  def screen_y
    ret = ostesc_screen_y
    return ret unless self.is_a?(Game_Player) || (defined?(Game_Follower) && self.is_a?(Game_Follower))
    return ret if jumping?
    res = Game_Map::REAL_RES_Y
    return ret if @real_y % res == 0 && @real_x % Game_Map::REAL_RES_X == 0
    return ret if @real_x % Game_Map::REAL_RES_X != 0   # solo al subir o bajar
    ty = (@real_y / res.to_f).round
    return ret if !OstEscalera.pisa?(self, @x, ty) && !OstEscalera.pisa?(self, @x, @y)
    f = (@real_y % res) / res.to_f
    ret - (OstEscalera::SALTO * Math.sin(f * Math::PI * OstEscalera::POR_CASILLA).abs).round
  end
end
