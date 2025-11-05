"""
Village Valley - Sound Manager
Verwaltung von Sounds und Musik
"""

from game.config import SOUNDS, SOUND_ENABLED, MUSIC_ENABLED, SOUND_VOLUME, MUSIC_VOLUME
import os


class SoundManager:
    """Verwaltet Sound-Effekte und Musik"""

    def __init__(self):
        self.sound_enabled = SOUND_ENABLED
        self.music_enabled = MUSIC_ENABLED
        self.sound_volume = SOUND_VOLUME
        self.music_volume = MUSIC_VOLUME

        self.sounds = {}
        self.current_music = None

        # Lade Sounds (wenn verfügbar)
        self._load_sounds()

    def _load_sounds(self):
        """
        Lädt Sound-Dateien

        Hinweis: Ursina unterstützt Audio über Panda3D
        """
        # Generiere Sounds wenn sie nicht existieren
        self._ensure_sounds_exist()

        for sound_name, sound_path in SOUNDS.items():
            if os.path.exists(sound_path):
                try:
                    # Ursina Audio
                    from ursina import Audio
                    self.sounds[sound_name] = Audio(sound_path, autoplay=False, loop=False)
                    print(f"[SoundManager] Sound geladen: {sound_name}")
                except Exception as e:
                    print(f"[SoundManager] Fehler beim Laden von {sound_name}: {e}")
                    self.sounds[sound_name] = None
            else:
                print(f"[SoundManager] Sound nicht gefunden: {sound_path}")
                self.sounds[sound_name] = None

    def _ensure_sounds_exist(self):
        """Generiert Sounds falls sie noch nicht existieren"""
        sounds_dir = "sounds"

        # Prüfe ob mindestens ein Sound fehlt
        needs_generation = False
        for sound_path in SOUNDS.values():
            if not os.path.exists(sound_path):
                needs_generation = True
                break

        if needs_generation:
            print("[SoundManager] Sounds fehlen, generiere prozedural...")
            try:
                from game.procedural_sounds import generate_all_sounds, generate_simple_music
                generate_all_sounds(sounds_dir)
                # Generiere auch Musik
                music_path = os.path.join(sounds_dir, "ambient.wav")
                if not os.path.exists(music_path):
                    generate_simple_music(music_path, duration=30.0)
            except Exception as e:
                print(f"[SoundManager] Fehler beim Generieren: {e}")

    def play_sound(self, sound_name: str):
        """
        Spielt einen Sound-Effekt ab

        Args:
            sound_name: Name des Sounds (z.B. "building_placed")
        """
        if not self.sound_enabled:
            return

        if sound_name in self.sounds and self.sounds[sound_name]:
            try:
                # Sound abspielen
                sound = self.sounds[sound_name]
                sound.volume = self.sound_volume
                sound.play()
            except Exception as e:
                print(f"[SoundManager] Fehler beim Abspielen von {sound_name}: {e}")

    def play_music(self, music_name: str = "ambient_music", loop: bool = True):
        """
        Spielt Hintergrundmusik ab

        Args:
            music_name: Name der Musik
            loop: Ob die Musik wiederholt werden soll
        """
        if not self.music_enabled:
            return

        if music_name in SOUNDS:
            try:
                from ursina import Audio
                music_path = SOUNDS[music_name]

                if os.path.exists(music_path):
                    self.current_music = Audio(music_path, loop=loop, autoplay=True)
                    self.current_music.volume = self.music_volume
                    print(f"[SoundManager] Musik gestartet: {music_name}")
                else:
                    print(f"[SoundManager] Musik-Datei nicht gefunden: {music_path}")
            except Exception as e:
                print(f"[SoundManager] Fehler beim Abspielen von Musik: {e}")

    def stop_music(self):
        """Stoppt die Hintergrundmusik"""
        if self.current_music:
            try:
                # self.current_music.stop()
                self.current_music = None
                print("[SoundManager] Musik gestoppt")
            except Exception as e:
                print(f"[SoundManager] Fehler beim Stoppen der Musik: {e}")

    def set_sound_volume(self, volume: float):
        """
        Setzt die Lautstärke für Sound-Effekte

        Args:
            volume: Lautstärke (0.0 - 1.0)
        """
        self.sound_volume = max(0.0, min(1.0, volume))
        print(f"[SoundManager] Sound-Lautstärke: {self.sound_volume}")

    def set_music_volume(self, volume: float):
        """
        Setzt die Lautstärke für Musik

        Args:
            volume: Lautstärke (0.0 - 1.0)
        """
        self.music_volume = max(0.0, min(1.0, volume))
        if self.current_music:
            try:
                # self.current_music.volume = self.music_volume
                pass
            except:
                pass
        print(f"[SoundManager] Musik-Lautstärke: {self.music_volume}")

    def toggle_sound(self):
        """Schaltet Sound-Effekte an/aus"""
        self.sound_enabled = not self.sound_enabled
        print(f"[SoundManager] Sound: {'AN' if self.sound_enabled else 'AUS'}")

    def toggle_music(self):
        """Schaltet Musik an/aus"""
        self.music_enabled = not self.music_enabled
        if not self.music_enabled:
            self.stop_music()
        else:
            self.play_music()
        print(f"[SoundManager] Musik: {'AN' if self.music_enabled else 'AUS'}")

    # ===== EVENT-BASIERTE SOUNDS =====

    def on_building_placed(self):
        """Spielt Sound wenn Gebäude platziert wird"""
        self.play_sound("building_placed")

    def on_building_upgraded(self):
        """Spielt Sound wenn Gebäude upgraded wird"""
        self.play_sound("building_upgraded")

    def on_resource_collected(self):
        """Spielt Sound wenn Ressource gesammelt wird"""
        self.play_sound("resource_collected")

    def on_button_click(self):
        """Spielt Sound bei Button-Klick"""
        self.play_sound("button_click")

    def on_error(self):
        """Spielt Sound bei Fehler"""
        self.play_sound("error")

    def on_achievement(self):
        """Spielt Sound bei Achievement"""
        self.play_sound("achievement")


# Singleton-Instanz
_sound_manager_instance = None


def get_sound_manager() -> SoundManager:
    """
    Gibt die globale SoundManager-Instanz zurück (Singleton)

    Returns:
        SoundManager Instanz
    """
    global _sound_manager_instance
    if _sound_manager_instance is None:
        _sound_manager_instance = SoundManager()
    return _sound_manager_instance
