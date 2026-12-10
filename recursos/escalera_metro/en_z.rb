# Vuelve el mapa 45 a la Z (salida por arriba, fila 0) y hace que Kaia SALGA de la boca del metro de Sonaja:
# aparece dentro de la boca (48-51, 53) y baja sola un paso a la acera.
W, H, TS = 25, 14, 59
copias = ENV["LOCALAPPDATA"].tr("\\", "/") + "/rmxp_motor/copias/"
sello = Time.now.strftime("%Y%m%d_%H%M%S")
%w[Tilesets.rxdata Map044.rxdata Map045.rxdata].each { |f| File.binwrite(copias + f.sub(".", "_antes_z_#{sello}."), File.binread(BASE + "Data/" + f)) }
paso = File.read(BASE + "../recursos/escalera_metro/paso.txt").lines.map(&:chomp)
tss = Marshal.load(File.binread(BASE + "Data/Tilesets.rxdata"))
(W * H).times { |i| tss[TS].passages[384 + i] = (paso[i / W][i % W] == "#") ? 15 : 0 }
File.binwrite(BASE + "Data/Tilesets.rxdata", Marshal.dump(tss))
def cmd(code, params, indent = 0); c = RPG::EventCommand.new(code, indent, params); c; end
def mov(code, params = []); m = RPG::MoveCommand.new(code, params); m; end
m = Marshal.load(File.binread(BASE + "Data/Map045.rxdata"))
m.events.each_value do |e|
  next unless e.name == "SalirASonaja"
  e.y = 0
  lista = e.pages[0].list
  lista.each { |c| c.parameters = [0, 44, e.x + 32, 53, 2, 1] if c.code == 201 }
  ruta = RPG::MoveRoute.new
  ruta.repeat = false; ruta.skippable = false
  ruta.list = [mov(37), mov(1), mov(38), mov(0)]          # atravesar, un paso abajo, dejar de atravesar
  fin = lista.pop                                         # el comando 0 del final
  lista.push(cmd(209, [-1, ruta]))
  ruta.list[0..-2].each { |mc| lista.push(cmd(509, [mc])) }
  lista.push(cmd(210, []))
  lista.push(fin)
end
File.binwrite(BASE + "Data/Map045.rxdata", Marshal.dump(m))
m44 = Marshal.load(File.binread(BASE + "Data/Map044.rxdata"))
m44.events.each_value do |e|
  next unless e.name == "BajarAlMetro"
  e.pages[0].list.each { |c| c.parameters = [0, 45, e.x - 32, 1, 2, 1] if c.code == 201 }
end
File.binwrite(BASE + "Data/Map044.rxdata", Marshal.dump(m44))
OUT << "ok " + sello
e = m.events.values.find { |q| q.name == "SalirASonaja" }
e.pages[0].list.each { |c| OUT << "  #{c.code} #{c.parameters.inspect[0, 90]}" }
