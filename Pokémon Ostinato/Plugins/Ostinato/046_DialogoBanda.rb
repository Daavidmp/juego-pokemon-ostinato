#===============================================================================
# Pokemon Ostinato - Los dialogos en la banda del combate (propuesta C del
# lienzo "Contenedor de dialogo - ideas" de Claude Design, elegida por David)
#
#   - Una banda negra al 78 % abajo (y 870, 210 de alto) con la esquina de la
#     izquierda cortada en diagonal, con la misma inclinacion que la banda de
#     los mensajes del combate.
#   - El retrato de quien habla, grande, abajo a la izquierda y delante de la
#     banda. El nombre en dorado, en mayusculas, encima de la frase; la frase
#     en blanco con la letra de los mensajes del combate (Barlow, OstEtiqueta).
#   - Va por encima de TODO (viewport z = Z_BANDA).
#   - Movimiento: la banda sube desde abajo, el retrato entra deslizandose y
#     se va hacia la izquierda al cambiar de quien habla, respira mientras
#     esta quieto y da saltitos mientras se escribe su frase; el nombre entra
#     de lado y la flecha de seguir bota.
#
#   Las frases se escriben EN EL MOMENTO desde el guion maestro
#   (recursos/dialogos_ostinato.txt; si no esta, la copia de Data/), asi que
#   no hacen falta PNG nuevos. Si un codigo no esta en el guion, se usa su PNG
#   de siempre, tenido de blanco.
#
#   Sustituye a OstDlg.run (006) y a su envoltorio de continuaciones (020).
#   Con BANDA_NUEVA = false vuelve el pergamino de antes.
#===============================================================================
module OstDlg
  BANDA_NUEVA = true

  Z_BANDA   = 200000
  BANDA_Y   = 870
  BANDA_H   = 210
  BANDA_X   = 420        # x del pie de la diagonal
  INCL      = 0.458      # la de la banda del combate: 66 px por 144 de alto
  BANDA_COL = Color.new(0, 0, 0, 199)
  TXT_X     = 560        # con la esquina cortada y sin retrato (acotaciones)
  TXT_X_SIN = 96         # sin dibujo: la banda entera y el texto pegado a la izquierda
  BANDA_W   = 3200       # la banda es mas larga que la pantalla: para llenarla se corre a la izquierda
  BANDA_PIE = 1100       # x del pie de la diagonal dentro de su dibujo
  TXT_X_RET = 680        # con retrato
  TXT_W     = 1180
  TXT_Y     = 934
  NOM_Y     = 886
  LETRA     = 44         # en el motor sale algo mas pequena que en el diseno
  LINEA     = 56
  NOM_LETRA = 34
  ORO       = Color.new(232, 196, 106)
  RET_ZOOM  = 1.07
  RET_MARGEN = 14        # el dibujo nunca se corta por la izquierda: su primer pixel queda aqui
  FLECHA_XY = [1860, 1036]
  OPC_X     = 1560       # las opciones de una pregunta, a la derecha de la banda

  class << self
    alias ostviejo_run run

    def run(guion, artes, ajustes = nil)
      return ostviejo_run(guion, artes, ajustes) if !BANDA_NUEVA
      return OstDlg::Banda.new(artes).run(banda_guion(guion))
    end

    # code => [nombre, texto], del guion maestro
    def textos
      return @textos if @textos
      @textos = {}
      ["../recursos/dialogos_ostinato.txt", "Data/dialogos_ostinato.txt"].each do |f|
        next if !File.exist?(f)
        begin
          File.open(f, "rb") do |io|
            io.read.force_encoding("UTF-8").each_line do |l|
              m = l.strip.match(/\A([A-Za-z]+\d\d)\s+([^:]+):\s?(.*)\z/)
              @textos[m[1]] = [m[2].strip, m[3].strip] if m
            end
          end
        rescue StandardError => e
          echoln("OstDlg.textos: #{e.message}")
        end
        break if @textos.length > 0
      end
      return @textos
    end

    # Cada frase del guion maestro se reparte en pantallas de dos lineas; las
    # que no estan, como antes: su PNG y sus continuaciones b, c, d.
    def banda_guion(guion)
      lista = []
      guion.each do |paso|
        if !paso.is_a?(Array) || !paso[0].is_a?(String) || ["pausa", "se", "haz", "tv"].include?(paso[0])
          lista.push(paso)
          next
        end
        t = textos[paso[0]]
        if t
          pantallas(t[1]).each { |p| lista.push([:frase, paso[0], paso[1], paso[2], p, t[0]]) }
        else
          lista.push([:png, paso[0], paso[1], paso[2]])
          ["b", "c", "d"].each do |s|
            break if !pbResolveBitmap(DIR + paso[0] + s)
            lista.push([:png, paso[0] + s, paso[1], paso[2]])
          end
        end
      end
      return lista
    end

    def letra_texto(b)
      OstCombate.letra_css(b, "OstEtiqueta", LETRA)
    end

    def pantallas(texto)
      b = Bitmap.new(8, 8)
      letra_texto(b)
      lineas = []
      actual = ""
      texto.split(" ").each do |p|
        prueba = actual == "" ? p : actual + " " + p
        if actual != "" && b.text_size(prueba).width > TXT_W
          lineas.push(actual)
          actual = p
        else
          actual = prueba
        end
      end
      lineas.push(actual) if actual != ""
      b.dispose
      res = []
      lineas.each_slice(2) { |s| res.push(s) }
      return res
    end

    def banda_bitmap
      b = Bitmap.new(BANDA_W, BANDA_H)
      BANDA_H.times do |y|
        xi = BANDA_PIE + (BANDA_H - y - 0.5) * INCL
        x0 = xi.ceil
        b.fill_rect(x0, y, BANDA_W - x0, 1, BANDA_COL)
        cubre = x0 - xi
        if cubre > 0.02
          b.fill_rect(x0 - 1, y, 1, 1, Color.new(0, 0, 0, (BANDA_COL.alpha * cubre).round))
        end
      end
      return b
    end

    def texto_bitmap(lineas)
      b = Bitmap.new(TXT_W + 40, LINEA * 2 + 20)
      letra_texto(b)
      lineas.each_with_index do |l, i|
        b.font.color = Color.new(0, 0, 0, 160)
        b.draw_text(0, i * LINEA + 2, b.width, LINEA, l)
        b.font.color = Color.new(255, 255, 255)
        b.draw_text(0, i * LINEA, b.width, LINEA, l)
      end
      return b
    end

    def nombre_bitmap(nombre)
      b = Bitmap.new(900, 64)
      OstCombate.letra_css(b, "OstTitulo", NOM_LETRA)
      txt = nombre.upcase
      b.font.color = Color.new(0, 0, 0, 150)
      b.draw_text(0, 2, 900, 60, txt)
      b.font.color = ORO
      b.draw_text(0, 0, 900, 60, txt)
      return b
    end

    # El puntero dorado que bota sobre quien habla en el mapa (la gente sin
    # dibujo). Se apunta a donde estaba el personaje ANTES de subir a 1920.
    alias ostmarca_preparar pnj_preparar
    def pnj_preparar(ev)
      ok = ostmarca_preparar(ev)
      @marca_sitio = nil
      begin
        @marca_sitio = pnj_sitio(ev) if ok
      rescue
        @marca_sitio = nil
      end
      return ok
    end

    alias ostmarca_soltar pnj_soltar
    def pnj_soltar
      ostmarca_soltar
      @marca_sitio = nil
    end

    def marca_sitio; return @marca_sitio; end

    def marca_bitmap
      b = Bitmap.new(44, 40)
      [[Color.new(58, 42, 16), 0], [ORO, 4]].each do |col, m|
        h = 34 - m * 2
        h.times do |y|
          med = (40 - m * 2) * (1.0 - y.to_f / h) / 2.0
          b.fill_rect((22 - med).round, y + 2 + m, [(2 * med).round, 1].max, 1, col)
        end
      end
      return b
    end

    # el triangulito blanco que apunta a la opcion elegida
    def cursor_bitmap
      b = Bitmap.new(20, 26)
      13.times do |i|
        b.fill_rect(i + 1, 1 + i, 1, 24 - i * 2, Color.new(255, 255, 255))
      end
      return b
    end

    # Pregunta con la banda: el codigo de la frase en el guion maestro y los de
    # las opciones (su texto, lo de detras de "Opcion:"). lado "cap" = sin nombre.
    def preguntar(codigo, opciones, lado = "cap", artes = {})
      t = textos[codigo]
      ops = opciones.map { |c| (textos[c] || ["", c])[1] }
      frase = t ? t[1] : codigo
      paso = [:frase, codigo, lado, nil, pantallas(frase)[0] || [frase], t ? t[0] : nil]
      return Banda.new(artes).preguntar(paso, ops)
    end

    def flecha_bitmap
      b = Bitmap.new(26, 18)
      16.times do |y|
        m = (24 - 2) * (1.0 - y / 15.0) / 2.0
        b.fill_rect((13 - m).round, y + 1, [(2 * m).round, 1].max, 1, Color.new(255, 255, 255))
      end
      return b
    end

    # Escribe el texto RENGLON A RENGLON: primero el de arriba de izquierda a
    # derecha y, cuando acaba, el de abajo. (Antes iba por columnas y los dos
    # renglones salian a la vez: el corto acababa antes y se veia raro.)
    # anchos: ancho de cada renglon; cabeza: cuanto se ha escrito en total.
    def anchos_lineas(lineas)
      b = Bitmap.new(8, 8)
      letra_texto(b)
      res = lineas.map { |l| b.text_size(l).width + 8 }
      b.dispose
      return res
    end

    def escribir(lienzo, fuente, anchos, cabeza)
      lienzo.clear
      ancho = fuente.width
      alto = fuente.height
      n = anchos.length
      ini = 0
      anchos.each_with_index do |aw, j|
        y0 = (n == 1) ? 0 : j * LINEA
        h = (j == n - 1) ? alto - y0 : LINEA
        aw = [aw, ancho].min
        hj = cabeza - ini
        ini += aw
        next if hj <= 0
        hecho = [(hj - VENTANA).to_i, aw].min
        hecho = hecho - (hecho % TIRA) if hecho < aw
        lienzo.blt(0, y0, fuente, Rect.new(0, y0, hecho, h)) if hecho > 0
        next if hecho >= aw
        i = [hecho, 0].max
        while i < aw && i < hj
          crece = [(hj - i) / VENTANA, 1.0].min
          at = [TIRA, aw - i].min
          lienzo.blt(i, y0 + ((1.0 - crece) * 6.0).to_i, fuente, Rect.new(i, y0, at, h), (255 * crece).to_i) if at > 0
          i += TIRA
        end
      end
    end

    def total_escritura(anchos)
      return anchos.inject(0) { |a, b| a + b } + VENTANA
    end

    def ease(t)
      t = 0.0 if t < 0
      t = 1.0 if t > 1
      return 1.0 - (1.0 - t)**3
    end
  end

  class Banda
    def initialize(artes)
      @artes = artes || {}
      @estado = {}
      @f = 0
      @abre = 0.0
      @abre_meta = 0.0
      @ret = {}
      @quien = nil
      @habla = false
      @nom_k = 0.0
      @marca_xy = OstDlg.marca_sitio
      @marca_k = 0.0
      @marca_meta = 0.0
      @flecha_k = 0.0
      @flecha_meta = 0.0
      @llena_k = 0.0
      @llena_meta = 0.0
    end

    def crear
      @e = OstDlg.gw.to_f / OstDlg::ART_W
      @vp = Viewport.new(0, 0, OstDlg.gw, OstDlg.gh)
      @vp.z = OstDlg::Z_BANDA
      @banda = Sprite.new(@vp)
      @banda.bitmap = OstDlg.banda_bitmap
      @banda.z = 10
      @nombre = Sprite.new(@vp)
      @nombre.z = 30
      @texto = Sprite.new(@vp)
      @texto.z = 30
      @flecha = Sprite.new(@vp)
      @flecha.bitmap = OstDlg.flecha_bitmap
      @flecha.z = 31
      @marca = Sprite.new(@vp)
      @marca.bitmap = OstDlg.marca_bitmap
      @marca.z = 5
      @marca.zoom_x = @marca.zoom_y = @e * 1.3
      @marca.opacity = 0
      [@banda, @nombre, @texto, @flecha].each { |s| s.zoom_x = s.zoom_y = @e; s.opacity = 0 }
      @txt_x = OstDlg::TXT_X
      animar
    end

    def soltar
      @ret.each_value { |r| OstDlg.soltar(r[:sp]) }
      [@banda, @nombre, @texto, @flecha, @marca].each { |s| OstDlg.soltar(s) }
      begin; @vp.dispose; rescue; end
    end

    def retrato(lado)
      return @ret[lado] if @ret[lado]
      d = @artes[lado]
      return nil if !d
      b = OstDlg.bmp(OstDlg::DIR + d[0])
      return nil if !b
      sp = Sprite.new(@vp)
      sp.bitmap = b
      sp.ox = 0
      sp.oy = b.height
      sp.z = 20
      sp.opacity = 0
      # donde empieza el dibujo de verdad (los PNG traen aire a la izquierda,
      # o ninguno, como los dedos de Kaia)
      izq = 0
      catch(:hay) do
        (0...b.width).step(2) do |x|
          (0...b.height).step(3) { |y| throw :hay if b.get_pixel(x, y).alpha > 30 }
          izq = x
        end
      end
      x0 = OstDlg::RET_MARGEN - izq * OstDlg::RET_ZOOM
      @ret[lado] = { :x0 => x0, :sp => sp, :k => 0.0, :meta => 0.0, :fase => @ret.length * 1.7 }
      return @ret[lado]
    end

    def tick
      @f += 1
      animar
      OstDlg.tick
    end

    def hasta(max = 60)
      n = 0
      while n < max
        break if yield
        tick
        n += 1
      end
    end

    def animar
      e = @e
      paso = 1.0 / 13
      @abre += (@abre_meta > @abre ? paso : -paso * 1.4)
      @abre = @abre_meta if (@abre - @abre_meta).abs < paso * 1.4
      a = OstDlg.ease(@abre)
      dy = (1.0 - a) * (OstDlg::BANDA_H + 40)
      # sin dibujo, la esquina cortada se va por la izquierda y la banda queda entera
      @llena_k += (@llena_meta > @llena_k ? 0.09 : -0.09)
      @llena_k = [[@llena_k, 0.0].max, 1.0].min
      lk = OstDlg.ease(@llena_k)
      @banda.x = ((OstDlg::BANDA_X - OstDlg::BANDA_PIE - lk * 560) * e).round
      @banda.y = ((OstDlg::BANDA_Y + dy) * e).round
      @banda.opacity = (255 * a).round
      # retratos
      @ret.each do |lado, r|
        if r[:retraso].to_i > 0
          r[:retraso] -= 1
        elsif r[:meta] > r[:k]
          r[:k] = [r[:k] + 1.0 / 16, r[:meta]].min
        elsif r[:meta] < r[:k]
          r[:k] = [r[:k] - 1.0 / 10, r[:meta]].max
        end
        sp = r[:sp]
        k = OstDlg.ease(r[:k])
        off = (1.0 - k) * -300
        vaiven = 2.0 * Math.sin(@f * 0.021 + r[:fase])
        salto = (@habla && lado == @quien) ? -(Math.sin(@f * 0.33).abs * 7.0) : 0.0
        resp = 0.010 * Math.sin(@f * 0.05 + r[:fase])
        sp.zoom_x = OstDlg::RET_ZOOM * e
        sp.zoom_y = OstDlg::RET_ZOOM * e * (1.0 + resp)
        sp.x = ((r[:x0] + off + vaiven.abs) * e).round
        sp.y = ((1080 + 8 + salto) * e).round
        sp.opacity = (255 * k).round
        sp.z = lado == @quien ? 21 : 20
      end
      # nombre, texto y flecha van con la banda
      @nom_k = [@nom_k + 1.0 / 10, 1.0].min
      nk = OstDlg.ease(@nom_k)
      @nombre.x = ((@txt_x + (1.0 - nk) * 28) * e).round
      @nombre.y = ((OstDlg::NOM_Y + dy) * e).round
      @nombre.opacity = (255 * nk * a).round
      @texto.x = (@txt_x * e).round
      @texto.y = ((OstDlg::TXT_Y + dy) * e).round
      @texto.opacity = (255 * a).round
      @flecha_k += (@flecha_meta > @flecha_k ? 0.08 : -0.2)
      @flecha_k = [[@flecha_k, 0.0].max, 1.0].min
      bote = Math.sin(@f * 0.12) * 5.0
      @flecha.x = (OstDlg::FLECHA_XY[0] * e).round
      @flecha.y = ((OstDlg::FLECHA_XY[1] + dy - 4 + bote) * e).round
      @flecha.opacity = (255 * @flecha_k * a).round
      if @marca_xy
        @marca_k += (@marca_meta > @marca_k ? 0.1 : -0.15)
        @marca_k = [[@marca_k, 0.0].max, 1.0].min
        mb = Math.sin(@f * 0.16).abs * 12.0
        @marca.x = ((@marca_xy[0] - 29) * e).round
        @marca.y = ((@marca_xy[1] - 34 - mb) * e).round
        @marca.opacity = (255 * OstDlg.ease(@marca_k) * a).round
      end
    end

    # todo fuera (banda y retratos) y el mapa limpio
    def cerrar
      @abre_meta = 0.0
      @flecha_meta = 0.0
      @ret.each_value { |r| r[:meta] = 0.0 }
      @quien = nil
      hasta(40) { @abre <= 0.0 && @ret.values.all? { |r| r[:k] <= 0.0 } }
    end

    def poner_nombre(nombre)
      OstDlg.swap(@nombre, nombre ? OstDlg.nombre_bitmap(nombre) : Bitmap.new(1, 1))
      @nom_k = 0.0
      @nombre_actual = nombre
    end

    def run(lista)
      OstDlg.hd_subir(@estado)
      crear
      fuente = nil
      begin
        lista.each do |paso|
          case paso[0]
          when "pausa"
            t0 = Time.now
            tick while (Time.now - t0) < paso[1]
          when "se"
            begin; pbSEPlay(paso[1], paso[2]); rescue; end
          when "haz"
            cerrar
            OstDlg.swap(@texto, Bitmap.new(1, 1))
            poner_nombre(nil)
            OstDlg.hd_bajar(@estado)
            paso[1].call if paso[1]
            OstDlg.hd_subir(@estado)
          when "tv"
            cerrar
            tv(paso)
          when :frase, :png
            fuente.dispose if fuente && !fuente.disposed?
            if paso[0] == :frase
              fuente = OstDlg.texto_bitmap(paso[4])
              @texto.color = Color.new(0, 0, 0, 0)
            else
              fuente = OstDlg.bmp(OstDlg::DIR + paso[1] + ".png")
              @texto.color = Color.new(255, 255, 255, 255)
            end
            frase(paso, fuente)
          end
        end
        cerrar
      ensure
        fuente.dispose if fuente && !fuente.disposed?
        soltar
        OstDlg.hd_bajar(@estado)
      end
    end

    def frase(paso, fuente, pregunta = false)
      lado = paso[2]
      espera = paso[3]
      # quien habla: su retrato (si la escena lo trae) y su nombre
      hablante = (!espera && lado != "cap") ? lado : nil
      r = hablante ? retrato(hablante) : nil
      nombre = nil
      if !espera && lado != "cap"
        d = @artes[lado]
        if d && d[3].to_s.include?("Interrogante")
          nombre = "???"
        elsif paso[0] == :frase
          nombre = paso[5]
        end
      end
      if r && hablante != @quien
        @ret.each { |l, o| o[:meta] = 0.0 if l != hablante }
        # el nuevo espera a que el anterior se haya ido casi del todo
        r[:retraso] = @ret.values.any? { |o| o != r && o[:k] > 0.2 } ? 7 : 0
        r[:meta] = 1.0
        @quien = hablante
      elsif !r && hablante
        # habla alguien sin retrato (la gente del mapa): fuera los que hubiera
        @ret.each_value { |o| o[:meta] = 0.0 }
        @quien = nil
      end
      con_retrato = @ret.values.any? { |o| o[:meta] > 0 }
      @llena_meta = (!con_retrato && lado != "cap") ? 1.0 : 0.0
      @marca_meta = (lado == "pnj" && !espera) ? 1.0 : 0.0
      @llena_k = @llena_meta if @abre <= 0.0   # si la banda aun no esta, sale ya con su forma
      @txt_x = con_retrato ? OstDlg::TXT_X_RET : (@llena_meta > 0 ? OstDlg::TXT_X_SIN : OstDlg::TXT_X)
      # el nombre nuevo entra cuando ya esta su retrato, no antes
      cambia = nombre != @nombre_actual
      poner_nombre(nil) if cambia
      ancho = fuente ? fuente.width : 1
      alto = fuente ? fuente.height : 1
      lienzo = Bitmap.new(ancho, alto)
      OstDlg.swap(@texto, lienzo)
      @flecha_meta = 0.0
      @abre_meta = 1.0
      hasta(30) { @abre >= 1.0 && (!r || r[:k] >= 0.6) }
      poner_nombre(nombre) if cambia
      # se escribe renglon a renglon, tira a tira
      @habla = true
      anchos = (paso[0] == :frase) ? OstDlg.anchos_lineas(paso[4]) : [ancho]
      total = OstDlg.total_escritura(anchos)
      cabeza = 0.0
      while cabeza < total
        cabeza += OstDlg::ESCRIBE * 1.4
        OstDlg.escribir(lienzo, fuente, anchos, cabeza) if fuente
        tick
        break if Input.trigger?(Input::C)
      end
      lienzo.clear
      lienzo.blt(0, 0, fuente, fuente.rect) if fuente
      @habla = false
      if espera
        t0 = Time.now
        while (Time.now - t0) < espera
          tick
          break if Input.trigger?(Input::C)
        end
        return
      end
      return if pregunta      # la respuesta la recoge preguntar
      @flecha_meta = 1.0
      loop do
        tick
        break if Input.trigger?(Input::C)
      end
      @flecha_meta = 0.0
    end

    # Una frase con opciones a la derecha de la banda (2026-12-10). Se elige con
    # arriba/abajo y C; X (atras) elige la ULTIMA opcion (el "No"). Devuelve el indice.
    def preguntar(paso, opciones)
      OstDlg.hd_subir(@estado)
      crear
      fuente = OstDlg.texto_bitmap(paso[4])
      @texto.color = Color.new(0, 0, 0, 0)
      filas = []
      cursor = nil
      sel = 0
      begin
        frase(paso, fuente, true)
        x0 = OstDlg::OPC_X
        y0 = OstDlg::TXT_Y + (opciones.length == 1 ? OstDlg::LINEA / 2 : 0)
        opciones.each_with_index do |o, i|
          s = Sprite.new(@vp)
          s.bitmap = OstDlg.texto_bitmap([o])
          s.zoom_x = s.zoom_y = @e
          s.x = (x0 * @e).round
          s.y = ((y0 + i * OstDlg::LINEA) * @e).round
          s.z = 32
          s.opacity = 0
          filas.push(s)
        end
        cursor = Sprite.new(@vp)
        cursor.bitmap = OstDlg.cursor_bitmap
        cursor.zoom_x = cursor.zoom_y = @e
        cursor.z = 32
        cursor.opacity = 0
        t = 0
        loop do
          t += 1
          tick
          k = [t / 10.0, 1.0].min
          filas.each_with_index { |s, i| s.opacity = ((i == sel ? 255 : 120) * k).round }
          vaiven = (1 - Math.cos(t * 2 * Math::PI / 54.0)) * 3.0
          cursor.x = ((x0 - 40 + vaiven) * @e).round
          cursor.y = ((y0 + sel * OstDlg::LINEA + 14) * @e).round
          cursor.opacity = (255 * k).round
          if Input.trigger?(Input::UP)
            sel = (sel - 1) % opciones.length
            pbPlayCursorSE rescue nil
          elsif Input.trigger?(Input::DOWN)
            sel = (sel + 1) % opciones.length
            pbPlayCursorSE rescue nil
          elsif Input.trigger?(Input::C)
            pbPlayDecisionSE rescue nil
            break
          elsif Input.trigger?(Input::B)
            sel = opciones.length - 1
            pbPlayCancelSE rescue nil
            break
          end
        end
        filas.each { |s| s.opacity = 0 }
        cursor.opacity = 0
        cerrar
      ensure
        filas.each { |s| OstDlg.soltar(s) }
        OstDlg.soltar(cursor) if cursor
        fuente.dispose if fuente && !fuente.disposed?
        soltar
        OstDlg.hd_bajar(@estado)
      end
      return sel
    end

    # una frase de la tele: su PNG a pantalla entera, como antes
    def tv(paso)
      s = Sprite.new(@vp)
      s.z = 5
      s.bitmap = OstDlg.bmp(OstDlg::DIR + paso[1] + ".png")
      s.zoom_x = s.zoom_y = @e
      s.opacity = 0
      begin
        (s.opacity += 24; tick) while s.opacity < 255
        t0 = Time.now
        armado = false
        while (Time.now - t0) < (paso[2] || 3.0)
          tick
          armado = true if !Input.press?(Input::C)
          break if armado && Input.trigger?(Input::C)
        end
        (s.opacity -= 24; tick) while s.opacity > 0
      ensure
        OstDlg.soltar(s)
      end
    end
  end
end
