# Pasa el mapa 45 a la escalera en U: paso del tileset 59, salida a Sonaja en la fila 13 y llegada desde Sonaja en la 12.
W, H, TS = 25, 14, 59
copias = ENV["LOCALAPPDATA"].tr("\\", "/") + "/rmxp_motor/copias/"
sello = Time.now.strftime("%Y%m%d_%H%M%S")
%w[Tilesets.rxdata Map044.rxdata Map045.rxdata].each { |f| File.binwrite(copias + f.sub(".", "_antes_u_#{sello}."), File.binread(BASE + "Data/" + f)) }
paso = File.read(BASE + "../recursos/escalera_metro/paso.txt").lines.map(&:chomp)
tss = Marshal.load(File.binread(BASE + "Data/Tilesets.rxdata"))
(W * H).times { |i| tss[TS].passages[384 + i] = (paso[i / W][i % W] == "#") ? 15 : 0 }
File.binwrite(BASE + "Data/Tilesets.rxdata", Marshal.dump(tss))
m = Marshal.load(File.binread(BASE + "Data/Map045.rxdata"))
m.events.each_value { |e| e.y = 13 if e.name == "SalirASonaja" }
File.binwrite(BASE + "Data/Map045.rxdata", Marshal.dump(m))
m44 = Marshal.load(File.binread(BASE + "Data/Map044.rxdata"))
m44.events.each_value do |e|
  next unless e.name == "BajarAlMetro"
  e.pages[0].list.each { |c| c.parameters = [0, 45, e.x - 32, 12, 8, 1] if c.code == 201 }
end
File.binwrite(BASE + "Data/Map044.rxdata", Marshal.dump(m44))
OUT << "ok " + sello
m.events.each_value { |e| OUT << "45 #{e.name} (#{e.x},#{e.y})" }
