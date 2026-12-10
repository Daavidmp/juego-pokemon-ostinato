# Monta la escalera del metro de Sonaja (mapa 45, tileset 59) y la conecta: tunel (18) <-> escalera <-> Sonaja (44).
# Se ejecuta con rmxp.ps1 -Script montar.rb 
MAPA, TS, W, H = 45, 59, 25, 14
NOMBRE = "Escalera metro Sonaja"
module GameData; class MapMetadata; end; end
copias = ENV["LOCALAPPDATA"].tr("\\", "/") + "/rmxp_motor/copias/"
sello = Time.now.strftime("%Y%m%d_%H%M%S")
%w[Tilesets.rxdata MapInfos.rxdata Map018.rxdata Map044.rxdata map_metadata.dat].each do |f|
  File.binwrite(copias + f.sub(".", "_antes_escalera_#{sello}."), File.binread(BASE + "Data/" + f))
end
paso = File.read(BASE + "../recursos/escalera_metro/paso.txt").lines.map(&:chomp)
n = W * H
# --- tileset 59
tss = Marshal.load(File.binread(BASE + "Data/Tilesets.rxdata"))
t = Marshal.load(Marshal.dump(tss[49]))
t.id = TS; t.name = "Escalera metro"; t.tileset_name = "EscaleraMetro"
t.passages = Table.new(384 + n); t.priorities = Table.new(384 + n); t.terrain_tags = Table.new(384 + n)
n.times { |i| t.passages[384 + i] = (paso[i / W][i % W] == "#") ? 15 : 0 }
tss[TS] = t
File.binwrite(BASE + "Data/Tilesets.rxdata", Marshal.dump(tss))
# --- los saltos (copia del evento de salida del 18, con su sonido y su fundido)
m18 = Marshal.load(File.binread(BASE + "Data/Map018.rxdata"))
molde = m18.events.values.find { |e| e.name == "SubirALaCiudad" }
salto = lambda do |id, nombre, x, y, a_mapa, dx, dy, dir|
  e = Marshal.load(Marshal.dump(molde))
  e.id = id; e.name = nombre; e.x = x; e.y = y
  e.pages[0].list.each { |c| c.parameters = [0, a_mapa, dx, dy, dir, 1] if c.code == 201 }
  e
end
# --- mapa 45
m = Marshal.load(File.binread(BASE + "Data/Map018.rxdata"))
m44 = Marshal.load(File.binread(BASE + "Data/Map044.rxdata"))
m.tileset_id = TS; m.width = W; m.height = H
m.data = Table.new(W, H, 3)
n.times { |i| m.data[i % W, i / W, 0] = 384 + i }
m.autoplay_bgm = true; m.bgm = m44.bgm.clone     # ya suena la ciudad: estamos a un paso de la calle
m.autoplay_bgs = false
m.encounter_list = []
m.events = {}
4.times do |k|
  m.events[k + 1] = salto.call(k + 1, "VolverTunel", 3 + k, 13, 18, 36 + k, 1, 2)
  m.events[k + 5] = salto.call(k + 5, "SalirASonaja", 16 + k, 0, 44, 48 + k, 54, 2)
end
File.binwrite(BASE + "Data/Map045.rxdata", Marshal.dump(m))
# --- el 18 sube a la escalera (Kaia aparece en el ultimo escalon, mirando arriba)
m18.events.each_value do |e|
  next unless e.name == "SubirALaCiudad"
  e.name = "SubirAEscaleraMetro"
  e.pages.each { |pg| pg.list.each { |c| c.parameters = [0, MAPA, e.x - 33, 12, 8, 1] if c.code == 201 } }
end
File.binwrite(BASE + "Data/Map018.rxdata", Marshal.dump(m18))
# --- Sonaja: la boca del metro baja a la escalera (aparece arriba del tramo 2, mirando abajo)
sig = m44.events.keys.max + 1
4.times do |k|
  m44.events[sig + k] = salto.call(sig + k, "BajarAlMetro", 48 + k, 53, MAPA, 16 + k, 1, 2)
end
File.binwrite(BASE + "Data/Map044.rxdata", Marshal.dump(m44))
# --- MapInfos (bajo Sonaja)
inf = Marshal.load(File.binread(BASE + "Data/MapInfos.rxdata"))
i = Marshal.load(Marshal.dump(inf[18]))
i.name = NOMBRE; i.parent_id = 44; i.order = inf.values.map(&:order).max + 1; i.expanded = false
inf[MAPA] = i
File.binwrite(BASE + "Data/MapInfos.rxdata", Marshal.dump(inf))
# --- metadatos (SnapEdges)
md = Marshal.load(File.binread(BASE + "Data/map_metadata.dat"))
x = Marshal.load(Marshal.dump(md[18]))
x.instance_variable_set(:@id, MAPA); x.instance_variable_set(:@real_name, NOMBRE)
%i[@battle_background @wild_battle_BGM @trainer_battle_BGM].each { |v| x.instance_variable_set(v, nil) }
md[MAPA] = x
File.binwrite(BASE + "Data/map_metadata.dat", Marshal.dump(md))
OUT << "ok mapa #{MAPA} tileset #{TS}; Sonaja eventos #{sig}-#{sig + 3}; copias #{sello}"
