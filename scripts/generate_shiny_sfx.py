#!/usr/bin/env python3
"""Generate an original, sample-free shiny discovery sound for Pokémon Sunset Arise."""
import math
import os
import random
import struct
import wave

OUT = "assets/audio/sfx/shiny-discovery.wav"
RATE = 48000
DURATION = 1.15
random.seed(20261221)

def env(t, start, length, attack=0.008, release=0.12):
    x = t - start
    if x < 0 or x > length:
        return 0.0
    a = min(1.0, x / max(attack, 1e-6))
    r = min(1.0, (length - x) / max(release, 1e-6))
    return max(0.0, min(a, r))

os.makedirs(os.path.dirname(OUT), exist_ok=True)
frames = []
for i in range(int(RATE * DURATION)):
    t = i / RATE
    s = 0.0
    # Three rising, bell-like partials: a short original "rare discovery" motif.
    for start, freq, length, amp in [
        (0.00, 880.0, 0.34, 0.42),
        (0.13, 1320.0, 0.40, 0.30),
        (0.31, 1760.0, 0.56, 0.25),
        (0.48, 2349.0, 0.48, 0.16),
    ]:
        e = env(t, start, length, 0.004, 0.22)
        s += amp * e * (math.sin(2*math.pi*freq*(t-start)) +
                        0.22*math.sin(2*math.pi*freq*2.01*(t-start)))
    # Soft, high-frequency sparkle texture with a deterministic decaying envelope.
    sparkle = 0.0
    for start, freq in [(0.08, 3100), (0.22, 3900), (0.39, 4700), (0.62, 5400)]:
        e = env(t, start, 0.15, 0.001, 0.12)
        sparkle += 0.045 * e * math.sin(2*math.pi*freq*(t-start))
    s += sparkle
    # Gentle tail, no external samples.
    s *= 0.82
    s = max(-0.95, min(0.95, s))
    frames.append(struct.pack("<h", int(s * 32767)))

with wave.open(OUT, "wb") as wav:
    wav.setnchannels(1)
    wav.setsampwidth(2)
    wav.setframerate(RATE)
    wav.writeframes(b"".join(frames))
print(f"Generated {OUT} ({len(frames)} samples at {RATE} Hz)")
