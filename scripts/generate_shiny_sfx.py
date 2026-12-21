#!/usr/bin/env python3
"""Generate original sample-free battle discovery and feedback sounds."""
import math
import os
import struct
import wave

RATE = 48000
OUT_DIR = "assets/audio/sfx"
os.makedirs(OUT_DIR, exist_ok=True)

def envelope(t, start, length, attack=0.006, release=0.12):
    x = t - start
    if x < 0 or x > length:
        return 0.0
    return max(0.0, min(1.0, x / max(attack, 1e-6), (length - x) / max(release, 1e-6)))

def render(name, duration, voices, noise=0.0):
    frames = []
    count = int(RATE * duration)
    for i in range(count):
        t = i / RATE
        sample = 0.0
        for start, freq, length, amp, bend in voices:
            e = envelope(t, start, length, 0.004, min(0.22, length * 0.45))
            local = max(0.0, t - start)
            phase = 2 * math.pi * (freq * local + bend * local * local)
            sample += amp * e * (math.sin(phase) + 0.16 * math.sin(phase * 2.01))
        if noise:
            # Deterministic high-frequency shimmer, synthesized without samples.
            import math as _math
            shimmer = sum(
                0.5 * math.sin(2 * math.pi * f * t) *
                envelope(t, st, ln, 0.001, 0.08)
                for st, f, ln in [(0.03, 3400, 0.12), (0.18, 4200, 0.13),
                                  (0.34, 5100, 0.16), (0.52, 5900, 0.18)]
            )
            sample += noise * shimmer
        sample = max(-0.92, min(0.92, sample * 0.82))
        frames.append(struct.pack("<h", int(sample * 32767)))
    path = os.path.join(OUT_DIR, name)
    with wave.open(path, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(RATE)
        wav.writeframes(b"".join(frames))
    print(f"Generated {path} ({count} samples at {RATE} Hz)")

# Rising four-note sparkle: rare Pokémon discovery cue.
render("shiny-discovery.wav", 1.15, [
    (0.00, 880, 0.34, 0.42, 0), (0.13, 1320, 0.40, 0.30, 0),
    (0.31, 1760, 0.56, 0.25, 0), (0.48, 2349, 0.48, 0.16, 0)
], noise=0.09)

# Bright, short ascending triad for a super-effective result.
render("super-effective.wav", 0.72, [
    (0.00, 660, 0.22, 0.32, 0), (0.09, 990, 0.25, 0.30, 0),
    (0.19, 1320, 0.43, 0.28, 0)
], noise=0.025)

# Sharper double accent for a critical hit.
render("critical-hit.wav", 0.58, [
    (0.00, 520, 0.13, 0.38, 0), (0.055, 1040, 0.18, 0.33, 0),
    (0.22, 780, 0.30, 0.28, 0)
])
