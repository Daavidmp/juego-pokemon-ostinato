# Sonidos de pandereta sintetizados (no habia ninguno): golpe (cada letra) y sacudida (la pandereta al pararse).
import sys, math, random, wave, struct
R = 44100
def golpe(buf, t0, amp, rnd):
    n0 = int(t0 * R)
    # sonajas: parciales metalicos que decaen rapido, cada una con su pequeno retraso
    for _ in range(14):
        f = rnd.uniform(3800, 9500); tau = rnd.uniform(0.05, 0.12); d = rnd.uniform(0, 0.012); ph = rnd.uniform(0, 6.28)
        a = amp * rnd.uniform(0.25, 0.6)
        for i in range(int((d + tau * 5) * R)):
            t = i / R - d
            if t < 0: continue
            j = n0 + i
            if j < len(buf): buf[j] += a * math.exp(-t / tau) * math.sin(6.2832 * f * t + ph)
    # chasquido de ruido (agudo) y un golpecito de parche grave, flojo
    prev = 0
    for i in range(int(0.08 * R)):
        t = i / R; x = rnd.uniform(-1, 1); hp = x - prev; prev = x
        j = n0 + i
        if j < len(buf):
            buf[j] += amp * 0.5 * hp * math.exp(-t / 0.02)
            buf[j] += amp * 0.35 * math.sin(6.2832 * 190 * t) * math.exp(-t / 0.03)
def guardar(nombre, buf):
    m = max(abs(v) for v in buf) or 1
    w = wave.open(nombre, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R)
    w.writeframes(b''.join(struct.pack('<h', int(v / m * 0.8 * 32767)) for v in buf)); w.close()
rnd = random.Random(7)
b = [0.0] * int(0.5 * R); golpe(b, 0.0, 1.0, rnd); guardar(sys.argv[1] + '/Pandereta golpe.wav', b)
b = [0.0] * int(0.8 * R)
for k, (t, a) in enumerate([(0, 1.0), (0.06, 0.8), (0.12, 0.9), (0.18, 0.65), (0.24, 0.75), (0.31, 0.5)]): golpe(b, t, a, rnd)
guardar(sys.argv[1] + '/Pandereta sacudida.wav', b)
print('ok')
