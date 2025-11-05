#!/usr/bin/env python3
"""
VILLAGE VALLEY - v0.3
Ein charmantes Aufbauspiel mit minimalistischer 3D-Ästhetik

Steuerung:
- Mausklick: Gebäude platzieren / auswählen
- Rechtsklick: Gebäude upgraden (wenn möglich)
- B: Baumenü öffnen/schließen
- ESC: Baumodus/Menüs abbrechen
- WASD: Kamera bewegen
- Mausrad: Zoom
- Q/E: Kamera rotieren
- SPACE: Pause/Fortsetzen
- 1/2/3: Spielgeschwindigkeit ändern
- F5: Speichern
- F9: Laden
- T: Tutorial überspringen
- S: Statistiken anzeigen
- A: Achievements anzeigen
"""

from ursina import Ursina, camera, color, mouse, held_keys, Vec3, time
from ursina import destroy, invoke
import sys

from game.config import (
    WINDOW_TITLE, WINDOW_SIZE, TARGET_FPS,
    CAMERA_START_POSITION, CAMERA_ROTATION,
    GAME_SPEEDS, AUTO_SAVE_INTERVAL
)
from game.resource_manager import ResourceManager
from game.grid import Grid
from game.building import create_building
from game.ui import GameUI
from game.population import PopulationManager
from game.tutorial import TutorialManager
from game.sound_manager import get_sound_manager
from game.save_system import SaveSystem, create_game_state, restore_game_state
from game.achievement_manager import AchievementManager
from game.statistics_manager import StatisticsManager


class VillageValleyGame:
    """Hauptspiel-Klasse"""

    def __init__(self, app):
        self.app = app
        self.paused = False
        self.game_speed = 1.0
        self.game_speed_index = 0
        self.game_time = 0
        self.autosave_timer = 0

        # Initialisiere Systeme
        self.resource_manager = ResourceManager()
        self.grid = Grid()
        self.population_manager = PopulationManager(self.resource_manager)
        self.tutorial_manager = TutorialManager()
        self.sound_manager = get_sound_manager()
        self.save_system = SaveSystem()

        # NEUE Systeme (v0.3)
        self.achievement_manager = AchievementManager()
        self.statistics = StatisticsManager()

        # UI (mit Tutorial-Manager)
        self.ui = GameUI(self.resource_manager, self.tutorial_manager)

        # Bauen-System
        self.preview_building = None
        self.buildings = []

        # Kamera Setup
        self.setup_camera()

        # Tutorial starten
        self.tutorial_manager.start()

        # Startmeldung
        self.ui.show_info("Willkommen bei Village Valley v0.3!", 5.0)

        # Musik starten
        self.sound_manager.play_music()

    def setup_camera(self):
        """Richtet die Kamera ein (isometrische Ansicht)"""
        camera.position = CAMERA_START_POSITION
        camera.rotation = CAMERA_ROTATION

    def update(self):
        """Update-Methode (wird jeden Frame aufgerufen)"""
        if not self.paused:
            dt = time.dt * self.game_speed

            # Game-Time
            self.game_time += dt

            # Statistik: Spielzeit
            self.statistics.add_playtime(dt)

            # Kamera-Steuerung
            self.handle_camera()

            # Input-Handling
            self.handle_input()

            # UI Update
            self.ui.update()

            # Bevölkerung Update
            self.population_manager.update(dt)

            # Tutorial Update
            self.tutorial_manager.update(dt, self)

            # Berechne Produktionsraten
            self.update_production_rates()

            # Zufriedenheits-Boni von Gebäuden
            self.update_happiness_bonuses()

            # Achievement-Check (jede Sekunde)
            if int(self.game_time) != int(self.game_time - dt):
                self.check_achievements()

            # Peak-Statistiken aktualisieren
            self.statistics.update_peaks(
                self.population_manager.get_population_count(),
                self.resource_manager.get("happiness")
            )

            # Autosave
            self.autosave_timer += dt
            if self.autosave_timer >= AUTO_SAVE_INTERVAL:
                self.autosave()
                self.autosave_timer = 0

    def handle_camera(self):
        """Verarbeitet Kamera-Bewegung"""
        if self.ui.save_menu and self.ui.save_menu.visible:
            return  # Keine Kamera-Bewegung im Menü

        if self.ui.statistics_screen.visible or self.ui.achievements_screen.visible:
            return  # Keine Kamera-Bewegung in Screens

        camera_speed = 10 * time.dt

        # WASD Bewegung
        if held_keys['w']:
            camera.position += camera.forward * camera_speed
        if held_keys['s']:
            camera.position -= camera.forward * camera_speed
        if held_keys['a']:
            camera.position -= camera.right * camera_speed
        if held_keys['d']:
            camera.position += camera.right * camera_speed

        # Zoom mit Mausrad
        if mouse.scroll:
            camera.position += camera.forward * mouse.scroll * 2

        # Rotation mit Q/E
        if held_keys['q']:
            camera.rotation_y -= 90 * time.dt
        if held_keys['e']:
            camera.rotation_y += 90 * time.dt

    def handle_input(self):
        """Verarbeitet Spieler-Input"""
        # Baumenü Toggle
        if held_keys['b']:
            self.ui.toggle_build_menu()
            held_keys['b'] = False

        # Statistiken
        if held_keys['s']:
            if not self.ui.statistics_screen.visible:
                self.ui.show_statistics()
            else:
                self.ui.statistics_screen.hide()
            held_keys['s'] = False

        # Achievements
        if held_keys['a']:
            if not self.ui.achievements_screen.visible:
                self.ui.show_achievements()
            else:
                self.ui.achievements_screen.hide()
            held_keys['a'] = False

        # Escape - Mehrere Funktionen
        if held_keys['escape']:
            if self.ui.save_menu and self.ui.save_menu.visible:
                self.ui.hide_save_menu()
            elif self.ui.statistics_screen.visible:
                self.ui.statistics_screen.hide()
            elif self.ui.achievements_screen.visible:
                self.ui.achievements_screen.hide()
            elif self.ui.selected_building_type:
                self.cancel_building()
            elif self.ui.build_menu.visible:
                self.ui.build_menu.visible = False
            held_keys['escape'] = False

        # Pause
        if held_keys['space']:
            self.toggle_pause()
            held_keys['space'] = False

        # Spielgeschwindigkeit
        if held_keys['1']:
            self.set_game_speed(0)
            held_keys['1'] = False
        if held_keys['2']:
            self.set_game_speed(1)
            held_keys['2'] = False
        if held_keys['3']:
            self.set_game_speed(2)
            held_keys['3'] = False

        # Speichern/Laden
        if held_keys['f5']:
            self.save_game()
            held_keys['f5'] = False
        if held_keys['f9']:
            self.load_game()
            held_keys['f9'] = False

        # Tutorial überspringen
        if held_keys['t'] and self.tutorial_manager.is_active():
            self.tutorial_manager.skip()
            self.ui.show_info("Tutorial übersprungen", 2.0)
            held_keys['t'] = False

        # Bauen-Modus
        if self.ui.selected_building_type:
            self.handle_building_placement()

        # Upgrade-Modus (Rechtsklick auf Gebäude)
        if mouse.right and mouse.hovered_entity:
            self.handle_building_upgrade(mouse.hovered_entity)
            mouse.right = False

    def handle_building_placement(self):
        """Verarbeitet das Platzieren von Gebäuden"""
        # Zeige Preview
        if mouse.hovered_entity == self.grid.terrain:
            grid_pos = self.grid.world_to_grid(mouse.world_point)
            world_pos = self.grid.grid_to_world(grid_pos[0], grid_pos[1])

            # Preview-Gebäude anzeigen
            if not self.preview_building:
                from game.config import BUILDINGS
                building_data = BUILDINGS[self.ui.selected_building_type]

                self.preview_building = create_building(
                    self.ui.selected_building_type,
                    grid_pos,
                    world_pos
                )
                self.preview_building.color = color.rgba(
                    building_data["color"].r * 255,
                    building_data["color"].g * 255,
                    building_data["color"].b * 255,
                    150  # Transparent
                )
            else:
                self.preview_building.position = world_pos

            # Platzieren bei Linksklick
            if mouse.left:
                self.place_building(self.ui.selected_building_type, grid_pos)
                mouse.left = False

    def place_building(self, building_type: str, grid_pos: tuple):
        """Platziert ein Gebäude"""
        from game.config import BUILDINGS

        building_data = BUILDINGS[building_type]

        # Prüfe Kosten
        if not self.resource_manager.can_afford(building_data["cost"]):
            self.ui.show_info("Nicht genug Ressourcen!", 2.0)
            self.sound_manager.on_error()
            return

        # Prüfe Position
        size = building_data.get("size", (1, 1))
        if not self.grid.is_valid_position(grid_pos[0], grid_pos[1], size):
            self.ui.show_info("Ungültige Position!", 2.0)
            self.sound_manager.on_error()
            return

        # Bezahle Kosten
        self.resource_manager.pay_cost(building_data["cost"])

        # Statistik: Münzen ausgegeben
        if "coins" in building_data["cost"]:
            self.statistics.track_coins_spent(building_data["cost"]["coins"])

        # Erstelle Gebäude
        world_pos = self.grid.grid_to_world(grid_pos[0], grid_pos[1])
        building = create_building(building_type, grid_pos, world_pos)

        # Registriere im Grid
        self.grid.place_building(building, grid_pos[0], grid_pos[1])
        self.buildings.append(building)

        # Füge Arbeiter/Population hinzu
        workers = building_data.get("workers", 0)
        if workers > 0:
            self.resource_manager.add("workers", workers)

        population = building_data.get("population", 0)
        if population > 0:
            self.population_manager.add_citizen(population)

        # Statistik: Gebäude gebaut
        self.statistics.track_building_built(building_type)

        self.ui.show_info(f"{building_data['name']} gebaut!", 2.0)
        self.sound_manager.on_building_placed()

        # Lösche Preview
        if self.preview_building:
            destroy(self.preview_building)
            self.preview_building = None

        # Tutorial-Check
        if self.tutorial_manager.is_active():
            step = self.tutorial_manager.get_current_step()
            if step and self.tutorial_manager.check_condition(self):
                self.tutorial_manager.advance()

    def handle_building_upgrade(self, entity):
        """Verarbeitet das Upgraden eines Gebäudes"""
        # Prüfe ob es ein Gebäude ist
        if not hasattr(entity, 'building_type'):
            return

        building = entity

        # Kann es upgraded werden?
        if not building.can_upgrade():
            if building.level >= 3:
                self.ui.show_info("Gebäude ist bereits auf maximaler Stufe!", 2.0)
            else:
                self.ui.show_info("Dieses Gebäude kann nicht upgraded werden!", 2.0)
            self.sound_manager.on_error()
            return

        # Kosten anzeigen
        upgrade_cost = building.get_upgrade_cost()
        cost_str = ", ".join([f"{v} {k.upper()}" for k, v in upgrade_cost.items()])

        # Kann bezahlt werden?
        if not self.resource_manager.can_afford(upgrade_cost):
            self.ui.show_info(f"Nicht genug für Upgrade! Kosten: {cost_str}", 3.0)
            self.sound_manager.on_error()
            return

        # Führe Upgrade durch
        success = building.upgrade(self.resource_manager)

        if success:
            # Statistik
            self.statistics.track_building_upgraded(building.building_type)
            if "coins" in upgrade_cost:
                self.statistics.track_coins_spent(upgrade_cost["coins"])

            self.ui.show_info(f"{building.building_data['name']} auf Level {building.level} upgraded!", 3.0)
            self.sound_manager.on_building_upgraded()
        else:
            self.ui.show_info("Upgrade fehlgeschlagen!", 2.0)
            self.sound_manager.on_error()

    def cancel_building(self):
        """Bricht den Baumodus ab"""
        if self.preview_building:
            destroy(self.preview_building)
            self.preview_building = None
        self.ui.cancel_building()

    def toggle_pause(self):
        """Pausiert/Fortsetzt das Spiel"""
        self.paused = not self.paused
        status = "PAUSIERT" if self.paused else "FORTSETZUNG"
        self.ui.show_info(status, 1.0)

    def set_game_speed(self, speed_index: int):
        """Setzt die Spielgeschwindigkeit"""
        if 0 <= speed_index < len(GAME_SPEEDS):
            self.game_speed_index = speed_index
            self.game_speed = GAME_SPEEDS[speed_index]
            time.dt_scale = self.game_speed
            self.ui.show_info(f"Geschwindigkeit: {self.game_speed}x", 1.5)
            self.ui.hud.speed_text.text = f"Speed: {self.game_speed}x"

    def update_production_rates(self):
        """Berechnet Produktions- und Verbrauchsraten"""
        production = {}
        consumption = {}

        for building in self.buildings:
            if hasattr(building, 'building_data'):
                # Produktion
                if "production" in building.building_data and building.is_producing:
                    prod_time = building.building_data.get("production_time", 1.0)
                    for resource, amount in building.building_data["production"].items():
                        rate = (amount / prod_time) * 60  # Pro Minute
                        production[resource] = production.get(resource, 0) + rate

                # Verbrauch
                if "consumption" in building.building_data and building.is_producing:
                    prod_time = building.building_data.get("production_time", 1.0)
                    for resource, amount in building.building_data["consumption"].items():
                        rate = (amount / prod_time) * 60  # Pro Minute
                        consumption[resource] = consumption.get(resource, 0) + rate

        self.resource_manager.update_rates(production, consumption)

    def update_happiness_bonuses(self):
        """Wendet Glücks-Boni von Gebäuden an"""
        from game.config import BUILDINGS

        for building in self.buildings:
            if hasattr(building, 'building_data'):
                bonus = building.building_data.get("happiness_bonus", 0)
                if bonus > 0:
                    # Wende Bonus auf Population an
                    radius = building.building_data.get("radius", 0)
                    self.population_manager.apply_happiness_bonus(
                        bonus * time.dt * 0.1,  # Langsam über Zeit
                        radius,
                        building.position
                    )

    def check_achievements(self):
        """Prüft Achievements und zeigt Benachrichtigungen"""
        newly_unlocked = self.achievement_manager.check_achievements(self)

        for achievement_id in newly_unlocked:
            # Zeige Benachrichtigung
            self.ui.show_achievement_notification(achievement_id)
            # Spiele Sound
            self.sound_manager.on_achievement()

    def save_game(self, slot: str = "manual"):
        """Speichert das Spiel"""
        try:
            game_state = create_game_state(self)

            # Füge neue Daten hinzu
            game_state["achievements"] = self.achievement_manager.save_state()
            game_state["statistics"] = self.statistics.save_state()

            success = self.save_system.save_game(game_state, slot)

            if success:
                self.ui.show_info("Spiel gespeichert!", 2.0)
                self.sound_manager.play_sound("achievement")
            else:
                self.ui.show_info("Fehler beim Speichern!", 2.0)
                self.sound_manager.on_error()
        except Exception as e:
            print(f"[Game] Fehler beim Speichern: {e}")
            import traceback
            traceback.print_exc()
            self.ui.show_info("Fehler beim Speichern!", 2.0)
            self.sound_manager.on_error()

    def load_game(self, slot: str = "manual"):
        """Lädt das Spiel"""
        try:
            game_state = self.save_system.load_game(slot)

            if game_state:
                success = restore_game_state(self, game_state)

                # Lade neue Daten
                if "achievements" in game_state:
                    self.achievement_manager.load_state(game_state["achievements"])
                if "statistics" in game_state:
                    self.statistics.load_state(game_state["statistics"])

                if success:
                    self.ui.show_info("Spiel geladen!", 2.0)
                    self.sound_manager.play_sound("achievement")
                else:
                    self.ui.show_info("Fehler beim Laden!", 2.0)
                    self.sound_manager.on_error()
            else:
                self.ui.show_info("Kein Speicherstand gefunden!", 2.0)
                self.sound_manager.on_error()
        except Exception as e:
            print(f"[Game] Fehler beim Laden: {e}")
            import traceback
            traceback.print_exc()
            self.ui.show_info("Fehler beim Laden!", 2.0)
            self.sound_manager.on_error()

    def autosave(self):
        """Erstellt einen Autosave"""
        print("[Game] Autosave...")
        self.save_game(slot="autosave")


def main():
    """Haupteinstiegspunkt"""
    # Erstelle Ursina-App
    app = Ursina(
        title=WINDOW_TITLE,
        borderless=False,
        fullscreen=False,
        development_mode=False,
        vsync=True
    )

    # Setze Fenstergröße
    window.size = WINDOW_SIZE

    # Erstelle Spiel
    global game
    game = VillageValleyGame(app)

    # Update-Funktion registrieren
    def update():
        game.update()

    app.update = update

    # Starte Spiel
    app.run()


if __name__ == "__main__":
    # Importiere window hier für Fensterkonfiguration
    from ursina import window
    main()
