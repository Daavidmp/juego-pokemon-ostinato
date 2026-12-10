# Anade a los eventos "SalirASonaja" del mapa 45 la llamada al cartel (tras el paso a la acera).
copias = ENV["LOCALAPPDATA"].tr("\\", "/") + "/rmxp_motor/copias/"
sello = Time.now.strftime("%Y%m%d_%H%M%S")
File.binwrite(copias + "Map045_antes_cartel_#{sello}.rxdata", File.binread(BASE + "Data/Map045.rxdata"))
m = Marshal.load(File.binread(BASE + "Data/Map045.rxdata"))
m.events.each_value do |e|
  next unless e.name == "SalirASonaja"
  l = e.pages[0].list
  next if l.any? { |c| c.code == 355 }
  i = l.index { |c| c.code == 210 }
  l.insert(i + 1, RPG::EventCommand.new(355, 0, ["OstCartelSonaja.mostrar"]))
end
File.binwrite(BASE + "Data/Map045.rxdata", Marshal.dump(m))
OUT << "ok " + sello
m.events.values.find { |q| q.name == "SalirASonaja" }.pages[0].list.each { |c| OUT << "  #{c.code} #{c.parameters.inspect[0, 60]}" }
