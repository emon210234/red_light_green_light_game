"""Generate the green/red light cues (assets/green_light.wav, assets/red_light.wav).

Both are simple two-tone chimes made with numpy, so these cues are original.
Run once with: python make_sounds.py
"""
import wave
import numpy as np

RATE = 44100


def tone(freq, seconds):
    t = np.arange(int(RATE * seconds)) / RATE
    envelope = np.exp(-4 * t)  # bell-like fade out
    return np.sin(2 * np.pi * freq * t) * envelope


def save(path, freqs):
    samples = np.concatenate([tone(f, 0.35) for f in freqs])
    data = (samples * 0.6 * 32767).astype(np.int16)
    with wave.open(path, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(RATE)
        f.writeframes(data.tobytes())


if __name__ == "__main__":
    save("assets/green_light.wav", [659.25, 880.0])  # E5 then A5: rising = go
    save("assets/red_light.wav", [880.0, 523.25])    # A5 then C5: falling = stop
