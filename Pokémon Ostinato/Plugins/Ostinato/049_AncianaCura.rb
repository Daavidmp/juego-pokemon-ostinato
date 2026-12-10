#===============================================================================
# Pokemon Ostinato - La anciana de la puerta cura a los Pokemon (2026-12-10)
#
#   La "Anciana de la puerta" de Pueblo Preludio (mapa 2, evento 13) dice
#   VecTxt05-06. Cuando Kaia ya lleva algun Pokemon (desde que elige inicial),
#   en vez de eso se los cura: VecTxt19, el sonido de curar, VecTxt20 (aviso)
#   y VecTxt21. Sin tocar el mapa: se engancha a OstinatoVecinos.hablar.
#===============================================================================
module OstinatoAncianaCura
  MAPA = 2
  NOMBRE = "Anciana de la puerta"
  ME = "Pkmn healing"

  def self.toca?(prefijo, desde)
    return false if prefijo != "VecTxt" || desde != 5
    return false if !$game_map || $game_map.map_id != MAPA
    return false if !$player || !$player.party || $player.party.length == 0
    return true
  end

  def self.curar
    ev = nil
    begin
      ev = $game_map.events.values.find { |e| e.name == NOMBRE }
    rescue
      ev = nil
    end
    con_marca = false
    begin
      con_marca = OstDlg.pnj_preparar(ev)
    rescue
      con_marca = false
    end
    lado = con_marca ? "pnj" : "cap"
    begin
      OstDlg.run([["VecTxt19", lado]], {})
      begin
        pbMEPlay(ME)
      rescue
      end
      $player.heal_party
      OstDlg.esperar(1.6)
      OstDlg.run([["VecTxt20", "cap"]], {})
      OstDlg.run([["VecTxt21", lado]], {})
    ensure
      OstDlg.pnj_soltar if con_marca
    end
  end
end

module OstinatoVecinos
  class << self
    alias ostcura_hablar hablar
    def hablar(prefijo, desde, hasta = nil)
      if OstinatoAncianaCura.toca?(prefijo, desde)
        OstinatoAncianaCura.curar
        return
      end
      ostcura_hablar(prefijo, desde, hasta)
    end
  end
end
