"""
Village Valley - Procedural Sound Generation
Generiert einfache prozedural

e Sounds für das Spiel
"""

import wave
import struct
import math
import os


def generate_simple_tone(frequency: float, duration: float, volume: float = 0.3) -> bytes:
    """
    Generiert einen einfachen Sinuston

    Args:
        frequency: Frequenz in Hz
        duration: Dauer in Sekunden
        volume: Lautstärke (0.0 - 1.0)

    Returns:
        WAV-Daten als Bytes
    """
    sample_rate = 44100
    num_samples = int(sample_rate * duration)

    samples = []
    for i in range(num_samples):
        # Sinuswelle
        t = float(i) / sample_rate
        value = math.sin(2.0 * math.pi * frequency * t)

        # Envelope (Fade out)
        envelope = 1.0
        if i > num_samples * 0.7:
            envelope = 1.0 - ((i - num_samples * 0.7) / (num_samples * 0.3))

        # Konvertiere zu 16-bit Integer
        sample = int(value * volume * envelope * 32767)
        samples.append(sample)

    return samples


def save_wav(filename: str, samples: list, sample_rate: int = 44100):
    """
    Speichert Samples als WAV-Datei

    Args:
        filename: Dateiname
        samples: Liste von Samples
        sample_rate: Sample-Rate
    """
    with wave.open(filename, 'w') as wav_file:
        wav_file.setnchannels(1)  # Mono
        wav_file.setsampwidth(2)  # 16-bit
        wav_file.setframerate(sample_rate)

        # Schreibe Samples
        for sample in samples:
            wav_file.writeframes(struct.pack('<h', sample))


def generate_click_sound(filename: str):
    """Generiert einen Klick-Sound"""
    samples = generate_simple_tone(800, 0.05, 0.2)
    save_wav(filename, samples)


def generate_build_sound(filename: str):
    """Generiert einen "Gebäude platziert"-Sound"""
    # Zwei Töne übereinander
    samples1 = generate_simple_tone(400, 0.2, 0.15)
    samples2 = generate_simple_tone(600, 0.15, 0.10)

    # Mix
    samples = []
    for i in range(max(len(samples1), len(samples2))):
        s1 = samples1[i] if i < len(samples1) else 0
        s2 = samples2[i] if i < len(samples2) else 0
        samples.append(int((s1 + s2) / 2))

    save_wav(filename, samples)


def generate_error_sound(filename: str):
    """Generiert einen Error-Sound"""
    # Tiefer, kurzer Buzzer
    samples = generate_simple_tone(200, 0.15, 0.25)
    save_wav(filename, samples)


def generate_achievement_sound(filename: str):
    """Generiert einen Achievement-Sound"""
    # Aufsteigende Tonfolge
    samples = []
    frequencies = [523, 659, 784]  # C, E, G
    for freq in frequencies:
        samples.extend(generate_simple_tone(freq, 0.15, 0.2))

    save_wav(filename, samples)


def generate_collect_sound(filename: str):
    """Generiert einen Ressourcen-Sammel-Sound"""
    samples = generate_simple_tone(1200, 0.08, 0.15)
    save_wav(filename, samples)


def generate_upgrade_sound(filename: str):
    """Generiert einen Upgrade-Sound"""
    # Aufsteigender Sweep
    sample_rate = 44100
    duration = 0.3
    num_samples = int(sample_rate * duration)

    samples = []
    for i in range(num_samples):
        t = float(i) / sample_rate
        # Frequenz steigt von 400 zu 800 Hz
        frequency = 400 + (400 * t / duration)
        value = math.sin(2.0 * math.pi * frequency * t)

        # Envelope
        envelope = 1.0 - (t / duration)

        sample = int(value * 0.2 * envelope * 32767)
        samples.append(sample)

    save_wav(filename, samples)


def generate_all_sounds(sounds_dir: str = "sounds"):
    """
    Generiert alle Spiel-Sounds

    Args:
        sounds_dir: Verzeichnis für Sounds
    """
    # Erstelle Verzeichnis
    if not os.path.exists(sounds_dir):
        os.makedirs(sounds_dir)
        print(f"[ProceduralSounds] Erstelle Verzeichnis: {sounds_dir}")

    print("[ProceduralSounds] Generiere Sounds...")

    try:
        # Generiere alle Sounds
        generate_click_sound(os.path.join(sounds_dir, "click.wav"))
        print("  ✓ click.wav")

        generate_build_sound(os.path.join(sounds_dir, "place.wav"))
        print("  ✓ place.wav")

        generate_error_sound(os.path.join(sounds_dir, "error.wav"))
        print("  ✓ error.wav")

        generate_achievement_sound(os.path.join(sounds_dir, "achievement.wav"))
        print("  ✓ achievement.wav")

        generate_collect_sound(os.path.join(sounds_dir, "collect.wav"))
        print("  ✓ collect.wav")

        generate_upgrade_sound(os.path.join(sounds_dir, "upgrade.wav"))
        print("  ✓ upgrade.wav")

        print("[ProceduralSounds] Alle Sounds generiert!")
        return True

    except Exception as e:
        print(f"[ProceduralSounds] Fehler beim Generieren: {e}")
        return False


def generate_simple_music(filename: str, duration: float = 30.0):
    """
    Generiert einfache Hintergrundmusik

    Args:
        filename: Dateiname
        duration: Dauer in Sekunden
    """
    sample_rate = 44100
    num_samples = int(sample_rate * duration)

    # Einfache pentatonische Melodie
    notes = [
        (523, 0.5),  # C
        (659, 0.5),  # E
        (784, 0.5),  # G
        (659, 0.5),  # E
        (523, 0.5),  # C
        (440, 0.5),  # A
        (523, 1.0),  # C
    ]

    samples = []
    t_offset = 0

    # Wiederhole Melodie
    while t_offset < duration:
        for freq, note_duration in notes:
            note_samples = generate_simple_tone(freq, note_duration, 0.1)
            samples.extend(note_samples)
            t_offset += note_duration

            if t_offset >= duration:
                break

    # Schneide auf exakte Länge
    samples = samples[:num_samples]

    save_wav(filename, samples)
    print(f"[ProceduralSounds] Musik generiert: {filename}")


if __name__ == "__main__":
    # Teste Sound-Generierung
    generate_all_sounds()
    generate_simple_music("sounds/ambient.wav", duration=20.0)
