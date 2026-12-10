#===============================================================================
# Pokemon Ostinato - El cartel de Ciudad Sonaja (la primera vez que se llega)
#-------------------------------------------------------------------------------
# Lo llama el evento "SalirASonaja" de la escalera del metro (mapa 45) cuando
# Kaia ya ha dado el paso a la acera. Solo sale una vez (interruptor local
# [44, 0, "Cartel"]). La pantalla sube a 1920x1080 (como los dialogos).
#
# Cartel nuevo de David (Krita, Descargas/taller/letras_sonaja/cartel_sonaja.kra),
# con la animacion del video aprobado (recursos/cartel_sonaja/animar3.py):
#   cae la guirnalda de banderines con un rebote y las banderas se balancean;
#   las letras aparecen de izquierda a derecha; se queda; y a los 4,5 s todo
#   vuelve hacia atras (las letras se borran y la guirnalda sube).
# Piezas: Graphics/Titles/CartelSonaja2/ (recursos/cartel_sonaja/piezas_juego.py).
# Va por fotogramas (40 por segundo), no por reloj: asi no da tirones.
#===============================================================================
module OstCartelSonaja
  DIR    = "Graphics/Titles/CartelSonaja2/"
  CLAVE  = [44, 0, "Cartel"]
  FPS    = 40
  T_CAE  = 0.55              # la guirnalda tarda esto en caer
  ALTO   = 480               # desde cuanto mas arriba cae
  LX0, LX1, LT0, LT1 = 583, 1356, 0.9, 2.2   # las letras: de x0 a x1, entre t0 y t1
  SUAVE  = 120               # ancho del borde difuminado de las letras al aparecer
  TIRA   = 8                 # las letras se pintan en tiras de este ancho
  T_FIN  = 2.6               # aqui ya esta todo puesto
  INV    = 4.5               # aqui empieza a irse (marcha atras)
  DUR    = 7.6

  def self.visto?
    $game_self_switches[CLAVE] rescue false
  end

  ACTIVO = true

  def self.mostrar(forzar = false)
    return if !ACTIVO && !forzar
    return if visto? && !forzar
    $game_self_switches[CLAVE] = true
    # sin el cartelito de zona de siempre: este lo sustituye la primera vez
    begin
      $scene.spriteset.usersprites.each { |s| s.dispose if s.is_a?(LocationWindow) && !s.disposed? }
    rescue
    end
    estado = {}
    OstDlg.hd_subir(estado)
    begin
      animar
    ensure
      OstDlg.hd_bajar(estado)
    end
  end

  def self.leer_piezas
    datos = {}
    File.read(DIR + "piezas.txt").split("\n").each do |l|
      c = l.split
      datos[c[0]] = c[1..-1].map(&:to_i) if c.length > 1
    end
    datos
  end

  def self.clamp(v); v < 0 ? 0.0 : (v > 1 ? 1.0 : v.to_f); end

  # caida de la guirnalda: gravedad hasta tocar, luego un rebote que se apaga
  def self.caida(t)
    return -ALTO - 40 if t <= 0
    if t < T_CAE
      u = t / T_CAE
      return -ALTO * (1 - u * u)
    end
    s = t - T_CAE
    -14 * Math.exp(-5 * s) * Math.sin(9 * s).abs
  end

  # balanceo de cada bandera despues del golpe (grados)
  def self.giro(t, i)
    return 0.0 if t < T_CAE
    s = t - T_CAE
    fase = (i % 5) * 0.6
    amp = 10 + (i * 7) % 6
    amp * Math.exp(-2.6 * s) * Math.sin(7.5 * s + fase)
  end

  def self.animar
    e = Graphics.width / 1920.0
    d = leer_piezas
    vp = Viewport.new(0, 0, Graphics.width, Graphics.height)
    vp.z = 200500
    bitmaps = []
    cargar = lambda { |n| b = Bitmap.new(DIR + n + ".png"); bitmaps.push(b); b }
    sprites = []
    nuevo = lambda do |b, z|
      s = Sprite.new(vp)
      s.bitmap = b
      s.z = z
      s.zoom_x = e
      s.zoom_y = e
      sprites.push(s)
      s
    end
    cx0, cy0 = d["cuerda"]
    cuerda = nuevo.call(cargar.call("cuerda"), 10)
    cuerda.x = cx0 * e
    banderas = []
    d.keys.sort.each do |k|
      next if !k.start_with?("bandera_")
      x0, y0, px, py = d[k]
      s = nuevo.call(cargar.call(k), 11)
      s.ox = px
      s.oy = py
      s.x = (x0 + px) * e
      banderas.push([s, y0 + py, k[-2, 2].to_i])
    end
    lx, ly = d["letras"]
    lb = cargar.call("letras")
    tiras = []
    i = 0
    while i < lb.width
      s = nuevo.call(lb, 12)
      s.src_rect.set(i, 0, [TIRA, lb.width - i].min, lb.height)
      s.x = (lx + i) * e
      s.y = ly * e
      s.opacity = 0
      tiras.push([s, lx + i + (TIRA / 2.0)])
      i += TIRA
    end
    n = 0
    loop do
      t = n / FPS.to_f - 0.3
      break if t >= DUR - 0.3
      ta = (t <= INV) ? [t, T_FIN].min : T_FIN - (t - INV)
      dy = (ta <= 0) ? -2000 : caida(ta).round
      cuerda.y = (cy0 + dy) * e
      banderas.each do |s, y, k|
        s.y = (y + dy) * e
        s.angle = -giro(ta, k)
      end
      u = clamp((ta - LT0) / (LT1 - LT0))
      frente = LX0 - SUAVE + (LX1 - LX0 + 2 * SUAVE) * u
      tiras.each do |s, xc|
        s.opacity = (u >= 1) ? 255 : (u <= 0 ? 0 : (255 * clamp((frente - xc) / SUAVE)).round)
      end
      Graphics.update
      Input.update
      n += 1
    end
    sprites.each { |s| s.dispose if !s.disposed? }
    bitmaps.each { |b| b.dispose if !b.disposed? }
    vp.dispose
  end
end
