#===============================================================================
# Pokemon Ostinato - Kaia parpadea
#
#   Cuando Kaia esta parada, cada 2-6 s (al azar, y a veces dos veces seguidas)
#   cierra los ojos un momento: el jugador lleva la hoja <charset>_parp2
#   (Graphics/Characters/kaia_parp2.png, ojos cerrados en la columna del quieto;
#   la hace recursos/kaia_anim/parpadeo.py). Solo si esa hoja existe.
#===============================================================================
module OstParpadeo
  CERRADO = 0.12            # segundos con los ojos cerrados
  ENTRE   = [2.0, 6.0]      # segundos entre parpadeos (al azar)
  DOBLE   = 0.2             # probabilidad de parpadear dos veces seguidas
  @hojas = {}
  @proximo = nil
  @cerrado_hasta = 0

  def self.ahora; return System.uptime; end

  def self.hoja(nombre)
    return nil if !nombre || nombre.empty?
    @hojas[nombre] = pbResolveBitmap("Graphics/Characters/#{nombre}_parp2") ? "#{nombre}_parp2" : false if !@hojas.key?(nombre)
    return @hojas[nombre] || nil
  end

  # el nombre de la hoja que toca ahora (la de ojos cerrados durante el parpadeo)
  def self.nombre(jugador, nombre)
    t = ahora
    @proximo ||= t + ENTRE[0] + rand * (ENTRE[1] - ENTRE[0])
    if jugador.moving? || jugador.pattern != 0
      @cerrado_hasta = 0
      return nombre
    end
    if t >= @proximo
      @cerrado_hasta = t + CERRADO
      @proximo = rand < DOBLE ? t + CERRADO * 2.5 : t + ENTRE[0] + rand * (ENTRE[1] - ENTRE[0])
    end
    return nombre if t >= @cerrado_hasta
    return hoja(nombre) || nombre
  end
end

class Game_Player
  def character_name
    return OstParpadeo.nombre(self, @character_name) rescue @character_name
  end
end
