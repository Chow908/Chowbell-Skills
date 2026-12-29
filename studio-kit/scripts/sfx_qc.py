# Chowbell Games playbook script: sfx_qc.py
# Check generated sound effects (peaks, silence, length).
# Paths are placeholders (<PROJECT_DIR> etc.): edit them for your machine.
"""Audio QC (audio-qc): peak > 0.98, energy above 6 kHz relative to total (> -18 dB), clicks (>20 sample jumps over 0.5). Calibrate with known-good clips: python sfx_qc.py <dir>"""
import sys, os, wave, numpy as np
d = sys.argv[1] if len(sys.argv) > 1 else "<PROJECT_DIR>/Scripts/claude/sfx_today/"
bad = 0
print("%-28s %5s %6s %7s %6s %6s" % ("file", "dur", "peak", "HF dB", "clicks", "RMSdB"))
for f in sorted(os.listdir(d)):
    if not f.lower().endswith(".wav"): continue
    w = wave.open(d + f); n = w.getnframes(); sr = w.getframerate(); ch = w.getnchannels(); raw = np.frombuffer(w.readframes(n), "<i2").astype(float) / 32768
    x = raw.reshape(-1, ch).mean(1); X = np.abs(np.fft.rfft(x)) ** 2; fr = np.fft.rfftfreq(len(x), 1 / sr)
    hf = 10 * np.log10(X[fr > 6000].sum() / (X.sum() + 1e-12) + 1e-12); pk = np.max(np.abs(x)); clicks = int(np.sum(np.abs(np.diff(x)) > 0.5)); rms = 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
    flag = "FAIL" if (pk > 0.98 or hf > -18 or clicks > 20) else "ok"
    bad += flag == "FAIL"
    print("%-28s %5.2f %6.3f %7.1f %6d %6.1f %s" % (f[:28], n / sr, pk, hf, clicks, rms, flag))
print("fails:", bad)
