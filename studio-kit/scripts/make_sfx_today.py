# Chowbell Games playbook script: make_sfx_today.py
# Generate procedural sound effects in plain Python.
# Paths are placeholders (<PROJECT_DIR> etc.): edit them for your machine.
"""Procedural stand-in SFX for everything added Nov 29 (Claude): fishing, crows, water, mosquitoes, warden compound, playground creaks, wind in the corn, campfire, turtles.
numpy only. 44.1 kHz mono 16-bit WAVs in Scripts/claude/sfx_today/. Low-passed on purpose (QC rule: little energy above 6 kHz). Stand-ins until real takes are made (log them in the polish pass).
Run: python make_sfx_today.py ; then python sfx_qc.py"""
import numpy as np, wave, os
SR = 44100
OUT = "<PROJECT_DIR>/Scripts/claude/sfx_today/"; os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(29)
T = lambda s: np.arange(int(SR * s)) / SR

def noise(s): return rng.standard_normal(int(SR * s))

def bp(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    m = np.ones_like(f)
    if lo: m *= 1 / (1 + (lo / np.maximum(f, 1)) ** 4)
    if hi: m *= 1 / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * m, len(x))

def env(t, a, d, hold=0.0):
    e = np.minimum(t / max(a, 1e-4), 1.0) * np.exp(-np.maximum(t - a - hold, 0) / max(d, 1e-4)); return e

def damped(freq, s, decay, amp=1.0, ph=0.0):
    t = T(s); return amp * np.sin(2 * np.pi * freq * t + ph) * np.exp(-t / decay)

def place(buf, snd, at, g=1.0):
    i = int(at * SR); n = min(len(snd), len(buf) - i)
    if n > 0: buf[i:i + n] += snd[:n] * g
    return buf

def save(name, x, peak=0.8, loop=False):
    x = x - np.mean(x)
    if not loop:
        n = int(0.004 * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
    x = x / (np.max(np.abs(x)) + 1e-9) * peak
    w = wave.open(OUT + name + ".wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((x * 32767).astype("<i2").tobytes()); w.close()

def periodic_noise(s, lo, hi, seed=0):
    """Noise that wraps seamlessly: random phases on the FFT bins of exactly s seconds."""
    r = np.random.default_rng(seed); n = int(SR * s); f = np.fft.rfftfreq(n, 1 / SR)
    m = np.ones_like(f)
    if lo: m *= 1 / (1 + (lo / np.maximum(f, 1)) ** 4)
    if hi: m *= 1 / (1 + (f / hi) ** 4)
    X = m * np.exp(2j * np.pi * r.random(len(f))); X[0] = 0
    return np.fft.irfft(X, n)

# ---------------------------------------------------------------- fishing
def whoosh(s=0.75):
    t = T(s); lo = bp(noise(s), 120, 900); hi = bp(noise(s), 700, 4200)
    w = np.clip(np.sin(np.pi * np.clip(t / s, 0, 1)) ** 1.5, 0, 1); sweep = np.clip(t / s * 1.4, 0, 1)
    return (lo * (1 - sweep) + hi * sweep) * w
save("A_Fish_CastWhoosh", whoosh())
for k in range(2):
    b = np.zeros(int(SR * 0.22))
    for i in range(3): place(b, damped(2300 + 300 * k, 0.03, 0.004) + 0.5 * bp(noise(0.03), 1500, 4500) * env(T(0.03), 0.0005, 0.005), 0.005 + i * 0.055, 1 - 0.2 * i)
    save("A_Fish_ReelClick_%02d" % (k + 1), b)
t = T(0.28); f = 1200 + 1500 * (t / 0.28) ** 1.3
save("A_Fish_HookZip", (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.5 + bp(noise(0.28), 800, 4500) * 0.5) * env(t, 0.01, 0.09, 0.06))
for k in range(3):
    t = T(0.22); thump = np.sin(2 * np.pi * (95 + 15 * k) * t) * np.exp(-t / 0.05); slap = bp(noise(0.22), 500, 3200) * env(t, 0.002, 0.03)
    save("A_Fish_Flop_%02d" % (k + 1), thump * 1.1 + slap * 0.9)
def splash(s=0.7, lo=400, hi=4200):
    t = T(s); x = bp(noise(s), lo, hi) * env(t, 0.004, 0.14)
    for i in range(7): x += bp(noise(0.1), 500, 3000) * env(T(0.1), 0.002, 0.03) * 0.5 * np.pad(np.ones(1), (0, 0))[0] if False else 0
    b = np.zeros(len(t))
    for i in range(7): place(b, damped(500 + 150 * i, 0.12, 0.03, 0.4), 0.02 + i * 0.045 + rng.random() * 0.02)
    return x + b
save("A_Fish_LandSplash", splash())

# ---------------------------------------------------------------- crows: caw (harmonic buzz through a formant), wing flaps
def caw(dur, f0, f1, vib=18):
    t = T(dur); f = np.linspace(f0, f1, len(t)) * (1 + 0.03 * np.sin(2 * np.pi * vib * t)); ph = np.cumsum(f) / SR
    x = sum(np.sin(2 * np.pi * ph * h) / h ** 0.8 for h in range(1, 14))
    x = bp(x, 350, 3600) * (1 + 0.35 * bp(noise(dur), 0, 90) / 3)
    return x * env(t, 0.03, dur * 0.4, dur * 0.35)
for k, (n, f0, f1) in enumerate(((1, 560, 430), (2, 600, 470), (3, 520, 400))):
    b = np.zeros(int(SR * (0.8 if n < 3 else 1.5)))
    place(b, caw(0.42, f0, f1), 0.02)
    if k > 0: place(b, caw(0.38, f0 * 0.95, f1 * 0.93), 0.52)
    if k > 1: place(b, caw(0.34, f0 * 0.9, f1 * 0.9), 1.0)
    save("A_Crow_Caw_%02d" % (k + 1), b)
for k in range(3):
    b = np.zeros(int(SR * 0.42))
    for i in range(2): place(b, bp(noise(0.16), 90, 1100) * env(T(0.16), 0.01, 0.045), 0.02 + i * 0.19, 1 - 0.25 * i)
    save("A_Crow_Flap_%02d" % (k + 1), b)

# ---------------------------------------------------------------- water
for k in range(3):
    t = T(0.18); f = 1000 - 500 * (t / 0.18) ** 0.6 + 120 * k
    save("A_Water_Plip_%02d" % (k + 1), np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.05) + 0.2 * bp(noise(0.18), 800, 3500) * env(t, 0.001, 0.02))
t = T(0.55); f = 330 - 190 * (t / 0.55) ** 0.5
save("A_Water_TurtlePlop", np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.12) + 0.8 * bp(noise(0.55), 300, 3000) * env(t, 0.004, 0.11))
n = periodic_noise(8.0, 90, 800, 3); tt = T(8.0)
save("A_Water_Lapping_Loop", n * (0.55 + 0.45 * np.sin(2 * np.pi * (tt / 8.0) * 1 + 0.5)) * (0.7 + 0.3 * np.sin(2 * np.pi * 3 * tt / 8.0)), loop=True)
b = np.zeros(int(SR * 10))
for at in (0.6, 2.1, 3.0, 5.2, 6.4, 8.3, 9.1):
    t = T(0.14); place(b, np.sin(2 * np.pi * np.cumsum(900 - 400 * (t / 0.14) ** 0.6 + 80 * rng.random()) / SR) * np.exp(-t / 0.035) * 0.8, at)
b += 0.08 * periodic_noise(10.0, 150, 1200, 5)
save("A_Water_Drips_Loop", b, loop=True)

# ---------------------------------------------------------------- mosquitoes
tt = T(3.0); w1 = 590 + 25 * np.sin(2 * np.pi * 4 / 3.0 * tt); w2 = 640 + 30 * np.sin(2 * np.pi * 7 / 3.0 * tt + 1)
x = sum(np.sin(2 * np.pi * np.cumsum(w1) / SR * h) / h for h in (1, 2, 3)) + 0.7 * sum(np.sin(2 * np.pi * np.cumsum(w2) / SR * h) / h for h in (1, 2))
save("A_Mosquito_Buzz_Loop", bp(x, 400, 3200) * (0.7 + 0.3 * np.sin(2 * np.pi * 9 * tt / 3.0 * 3)), peak=0.5, loop=True)

# ---------------------------------------------------------------- warden compound
def metal_tick(f, d=0.05): return damped(f, d * 3, d) + 0.4 * bp(noise(d * 3), 1500, 5000) * env(T(d * 3), 0.0005, d * 0.5)
b = np.zeros(int(SR * 0.95))
for i in range(14): place(b, metal_tick(rng.uniform(1500, 4200), rng.uniform(0.012, 0.03)), 0.02 + i * 0.05 + rng.random() * 0.03, rng.uniform(0.4, 1.0))
save("A_Warden_ChainRattle", b)
b = np.zeros(int(SR * 0.4)); place(b, damped(820, 0.3, 0.06, 1.0) + damped(2350, 0.3, 0.03, 0.6) + 0.5 * bp(noise(0.3), 600, 4500) * env(T(0.3), 0.0005, 0.01), 0.01)
save("A_Warden_PadlockClunk", b)
b = np.zeros(int(SR * 0.55)); place(b, damped(140, 0.4, 0.07, 1.0) + damped(1150, 0.4, 0.09, 0.4) + 0.4 * bp(noise(0.4), 200, 2500) * env(T(0.4), 0.001, 0.03), 0.01)
save("A_Warden_PumpClunk", b)
b = np.zeros(int(SR * 0.9))
for i, at in enumerate((0.02, 0.2, 0.42, 0.6)): place(b, damped(88 + 8 * i, 0.25, 0.06, 1.0) + 0.6 * bp(noise(0.25), 100, 1500) * env(T(0.25), 0.002, 0.05), at, 1 - 0.15 * i)
for i in range(8): place(b, metal_tick(rng.uniform(1700, 3800), 0.02), 0.05 + i * 0.09, 0.45)
save("A_Warden_ShedRattle", b)
tt = T(2.0); hum = sum(np.sin(2 * np.pi * 120 * h * tt + h) / h ** 1.2 for h in (1, 2, 3, 4, 6)); hum *= 1 + 0.06 * np.sin(2 * np.pi * 3 * tt / 2.0 * 2)
save("A_Warden_LampHum_Loop", bp(hum, 70, 1500), peak=0.45, loop=True)

# ---------------------------------------------------------------- creaks (wood / rusty metal)
def creak(dur, f0, f1, mod=14, hard=1.0):
    t = T(dur); fr = np.interp(t, [0, dur * 0.5, dur], [f0, f1, f0 * 0.9]); ph = np.cumsum(fr) / SR
    x = sum(np.sin(2 * np.pi * ph * h + 0.3 * h) / h ** 0.6 for h in range(1, 9))
    x *= (0.55 + 0.45 * np.abs(np.sin(2 * np.pi * mod * t))) ** hard
    return bp(x, 220, 3500) * env(t, 0.12, dur * 0.35, dur * 0.3)
save("A_Creak_Swing", creak(1.5, 420, 560))
save("A_Creak_Seesaw", creak(1.1, 300, 390, 9))
save("A_Creak_Scarecrow", creak(0.95, 340, 280, 11))
save("A_Creak_BuildingSettle", creak(1.7, 150, 210, 6, 0.6))

# ---------------------------------------------------------------- wind in the corn, campfire, beach critters
tt = T(10.0); g = 0.55 + 0.45 * np.sin(2 * np.pi * 2 * tt / 10.0 + 1) * np.sin(2 * np.pi * 3 * tt / 10.0)
save("A_Wind_Corn_Loop", periodic_noise(10.0, 350, 2800, 8) * (0.6 + 0.4 * g) + 0.5 * periodic_noise(10.0, 1500, 4200, 9) * np.clip(g, 0, 1), peak=0.6, loop=True)
bed = periodic_noise(8.0, 60, 1800, 11) * 0.5; b = bed.copy()
r = np.random.default_rng(12)
for i in range(55):
    at = r.uniform(0.1, 7.5); pop = bp(noise(0.04), 500, 3000) * env(T(0.04), 0.0005, r.uniform(0.004, 0.012)) * r.uniform(0.3, 1.6); place(b, pop, at)
save("A_Fire_Crackle_Loop", b, peak=0.7, loop=True)
b = np.zeros(int(SR * 0.55))
for i in range(7): place(b, bp(noise(0.08), 700, 3600) * env(T(0.08), 0.004, 0.025), 0.02 + i * 0.07 + rng.random() * 0.02, rng.uniform(0.5, 1))
save("A_Turtle_Scuttle", b, peak=0.5)
b = np.zeros(int(SR * 0.4))
for i in range(5): place(b, bp(noise(0.05), 800, 2800) * env(T(0.05), 0.002, 0.012), 0.01 + i * 0.07, rng.uniform(0.4, 0.9))
save("A_Turtle_HatchlingTick", b, peak=0.4)
b = np.zeros(int(SR * 1.3))
for i in range(5): place(b, bp(noise(0.3), 200, 2600) * env(T(0.3), 0.04, 0.09), 0.05 + i * 0.24, rng.uniform(0.6, 1.0))
save("A_Turtle_NestDig", b, peak=0.6)
print("wrote", len([f for f in os.listdir(OUT) if f.endswith('.wav')]), "files")
