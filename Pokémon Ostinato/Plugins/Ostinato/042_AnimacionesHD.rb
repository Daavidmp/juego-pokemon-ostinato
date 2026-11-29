#===============================================================================
# Pokemon Ostinato - Las animaciones del combate a 1920x1080
#
#   Las animaciones de los ataques (las de Graphics/Animations) estan hechas
#   para la pantalla de 512x384 y Pokemon a tamano normal:
#   - las piezas "de pantalla" (foco 4) se quedaban arriba a la izquierda: aqui
#     se colocan con la misma regla que las de "usuario y objetivo" (la linea
#     entre los dos, la del editor llevada a la de verdad);
#   - las piezas pegadas al usuario o al objetivo se separaban de el como en
#     512: aqui se separan y crecen con el zoom de su Pokemon (x3 los tuyos,
#     x2 los del rival), y las de "usuario y objetivo"/"pantalla", con la media.
#   Los lanzamientos de Poke Ball (captura): la bola venia de y 246 y caia a y
#   112 (medidas de 512): aqui sale de abajo a la izquierda, va al centro del
#   Pokemon y bota en sus pies. Las bolas de todas las animaciones, a x2,5.
#===============================================================================
module OstAnimHD
  ZOOM_BOLA = 2.5
end

class PBAnimationPlayerX
  alias ostanim_update update
  def update
    antes = @old_frame
    ostanim_update
    return if !OstCombate.activo? || @frame < 0 || @old_frame == antes
    ost_ajustar(@animation[@frame])
  end

  def ost_k_de(s)
    return s.ost_k.to_f if s && !s.disposed? && s.respond_to?(:ost_k)
    return OstCombate::ESCALA.to_f
  end

  def ost_ajustar(frame)
    return if !frame
    ku = ost_k_de(@usersprite)
    kt = ost_k_de(@targetsprite)
    km = (ku + kt) / 2.0
    linea = @srcLine && @dstLine && (@dstLine[2] - @dstLine[0]).abs > 1 && (@dstLine[3] - @dstLine[1]).abs > 1
    frame.length.times do |i|
      cel = frame[i]
      next if !cel
      s = @animsprites[i]
      next if !s || s.disposed?
      cx = cel[AnimFrame::X]
      cy = cel[AnimFrame::Y]
      k = km
      case cel[AnimFrame::FOCUS]
      when 1   # objetivo
        k = kt
        s.x = @targetOrig[0] + (cx - Battle::Scene::FOCUSTARGET_X) * kt
        s.y = @targetOrig[1] + (cy - Battle::Scene::FOCUSTARGET_Y) * kt
      when 2   # usuario
        k = ku
        s.x = @userOrig[0] + (cx - Battle::Scene::FOCUSUSER_X) * ku
        s.y = @userOrig[1] + (cy - Battle::Scene::FOCUSUSER_Y) * ku
      when 4   # pantalla
        if linea
          p = transformPoint(@srcLine[0], @srcLine[1], @srcLine[2], @srcLine[3],
                             @dstLine[0], @dstLine[1], @dstLine[2], @dstLine[3], cx, cy)
          s.x = p[0]
          s.y = p[1]
        else
          # sin linea (el usuario es el objetivo): alrededor del usuario
          k = ku
          s.x = @userOrig[0] + (cx - Battle::Scene::FOCUSUSER_X) * ku
          s.y = @userOrig[1] + (cy - Battle::Scene::FOCUSUSER_Y) * ku
        end
      end
      next if i < 2   # los propios Pokemon: su zoom ya lo lleva 016
      s.zoom_x *= k
      s.zoom_y *= k
    end
  end
end

# las bolas y sus destellos (los sprites propios de la animacion), mas grandes
module OstAnimHD
  module Bolas
    def update
      super
      return if !OstCombate.activo?
      @pictureEx.each_with_index do |p, i|
        s = @pictureSprites[i]
        next if !s || s.disposed? || !@tempSprites.include?(s)
        s.zoom_x = p.zoom_x / 100.0 * OstAnimHD::ZOOM_BOLA
        s.zoom_y = p.zoom_y / 100.0 * OstAnimHD::ZOOM_BOLA
      end
    end
  end
end

[Battle::Scene::Animation::PokeballPlayerSendOut, Battle::Scene::Animation::PokeballTrainerSendOut,
 Battle::Scene::Animation::BattlerRecall, Battle::Scene::Animation::PokeballThrowCapture,
 Battle::Scene::Animation::PokeballThrowDeflect].each { |c| c.prepend(OstAnimHD::Bolas) }

class Battle::Scene::Animation::PokeballThrowCapture
  alias ostanim_createProcesses createProcesses
  def createProcesses
    return ostanim_createProcesses if !OstCombate.activo?
    ost_createProcesses_hd
  end

  # la de la v21 (Battle_Scene_Animations) con las medidas de 1920x1080
  def ost_createProcesses_hd
    # Calculate start and end coordinates for battler sprite movement
    batSprite = @sprites["pokemon_#{@battler.index}"]
    shaSprite = @sprites["shadow_#{@battler.index}"]
    traSprite = @sprites["player_1"]
    ballPos = Battle::Scene.pbBattlerPosition(@battler.index, batSprite.sideSize)
    battlerStartX = batSprite.x
    battlerStartY = batSprite.y
    ballStartX = -30
    ballStartY = 692
    ballMidX   = 0   # Unused in arc calculation
    ballMidY   = 219
    ballEndX   = batSprite.x
    ballEndY   = getSpriteCenter(batSprite)[1].round
    ballGroundY = batSprite.y - 4
    # Set up Poke Ball sprite
    ball = addBallSprite(ballStartX, ballStartY, @poke_ball)
    ball.setZ(0, batSprite.z + 1)
    @ballSpriteIndex = (@success) ? @tempSprites.length - 1 : -1
    # Set up trainer sprite (only visible in Safari Zone battles)
    if @showingTrainer && traSprite && traSprite.bitmap && traSprite.bitmap.width >= traSprite.bitmap.height * 2
      trainer = addSprite(traSprite, PictureOrigin::BOTTOM)
      # Trainer animation
      ballStartX, ballStartY = trainerThrowingFrames(ball, trainer, traSprite)
    end
    delay = ball.totalDuration   # 0 or 7
    # Poke Ball arc animation
    if @critCapture
      ball.setSE(delay, "Battle critical catch throw")
    else
      ball.setSE(delay, "Battle throw")
    end
    createBallTrajectory(ball, delay, 16,
                         ballStartX, ballStartY, ballMidX, ballMidY, ballEndX, ballEndY)
    ball.setZ(9, batSprite.z + 1)
    ball.setSE(delay + 16, "Battle ball hit")
    # Poke Ball opens up
    delay = ball.totalDuration + 6
    ballOpenUp(ball, delay, @poke_ball, true, false)
    # Set up battler sprite
    battler = addSprite(batSprite, PictureOrigin::BOTTOM)
    # Poke Ball absorbs battler
    delay = ball.totalDuration
    ballBurstCapture(delay, ball, ballEndX, ballEndY, @poke_ball)
    # NOTE: The Pokemon does not change color while being absorbed into a Poke
    #       Ball during a capture attempt. This may be an oversight in HGSS.
    #       It's hard to spot due to the ball burst animation being played on
    #       top of it.
    battler.setSE(delay, "Battle jump to ball")
    battler.moveXY(delay, 5, ballEndX, ballEndY)
    battler.moveZoom(delay, 5, 0)
    battler.setVisible(delay + 5, false)
    if @shadowVisible
      # Set up shadow sprite
      shadow = addSprite(shaSprite, PictureOrigin::CENTER)
      # Shadow animation
      shadow.moveOpacity(delay, 5, 0)
      shadow.moveZoom(delay, 5, 0)
      shadow.setVisible(delay + 5, false)
    end
    # Poke Ball closes
    delay = ball.totalDuration
    ballSetClosed(ball, delay, @poke_ball)
    ball.moveTone(delay, 3, Tone.new(96, 64, -160, 160))
    ball.moveTone(delay + 5, 3, Tone.new(0, 0, 0, 0))
    # Poke Ball critical capture animation
    delay = ball.totalDuration + 3
    if @critCapture
      ball.setSE(delay, "Battle ball shake")
      ball.moveXY(delay, 1, ballEndX + 10, ballEndY)
      ball.moveXY(delay + 1, 2, ballEndX - 10, ballEndY)
      ball.moveXY(delay + 3, 2, ballEndX + 10, ballEndY)
      ball.setSE(delay + 4, "Battle ball shake")
      ball.moveXY(delay + 5, 2, ballEndX - 10, ballEndY)
      ball.moveXY(delay + 7, 1, ballEndX, ballEndY)
      delay = ball.totalDuration + 3
    end
    # Poke Ball drops to the ground
    4.times do |i|
      t = [4, 4, 3, 2][i]   # Time taken to rise or fall for each bounce
      d = [1, 2, 4, 8][i]   # Fraction of the starting height each bounce rises to
      delay -= t if i == 0
      if i > 0
        ball.setZoomXY(delay, 100 + (5 * (5 - i)), 100 - (5 * (5 - i)))   # Squish
        ball.moveZoom(delay, 2, 100)                      # Unsquish
        ball.moveXY(delay, t, ballEndX, ballGroundY - ((ballGroundY - ballEndY) / d))
      end
      ball.moveXY(delay + t, t, ballEndX, ballGroundY)
      ball.setSE(delay + (2 * t), "Battle ball drop", 100 - (i * 7))
      delay = ball.totalDuration
    end
    battler.setXY(ball.totalDuration, ballEndX, ballGroundY)
    # Poke Ball shakes
    delay = ball.totalDuration + 12
    [@numShakes, 3].min.times do |i|
      ball.setSE(delay, "Battle ball shake")
      ball.moveXY(delay, 2, ballEndX - (5 * (4 - i)), ballGroundY)
      ball.moveAngle(delay, 2, 5 * (4 - i))   # positive means counterclockwise
      ball.moveXY(delay + 2, 4, ballEndX + (5 * (4 - i)), ballGroundY)
      ball.moveAngle(delay + 2, 4, -5 * (4 - i))   # negative means clockwise
      ball.moveXY(delay + 6, 2, ballEndX, ballGroundY)
      ball.moveAngle(delay + 6, 2, 0)
      delay = ball.totalDuration + 8
    end
    if @success
      # Pokemon was caught
      ballCaptureSuccess(ball, delay, ballEndX, ballGroundY)
    else
      # Poke Ball opens
      ball.setZ(delay, batSprite.z - 1)
      ballOpenUp(ball, delay, @poke_ball, false)
      ballBurst(delay, ball, ballEndX, ballGroundY, @poke_ball)
      ball.moveOpacity(delay + 2, 2, 0)
      # Battler emerges
      col = getBattlerColorFromPokeBall(@poke_ball)
      col.alpha = 255
      battler.setColor(delay, col)
      battlerAppear(battler, delay, battlerStartX, battlerStartY, batSprite, col)
      if @shadowVisible
        shadow.setVisible(delay + 5, true)
        shadow.setZoom(delay + 5, 100)
        shadow.moveOpacity(delay + 5, 10, 255)
      end
    end
  end

end
