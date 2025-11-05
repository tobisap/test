#!/usr/bin/env python3
"""
VILLAGE VALLEY - Prototype v0.1
Ein charmantes Aufbauspiel mit minimalistischer 3D-Ästhetik

Steuerung:
- Mausklick: Gebäude platzieren / auswählen
- B: Baumenü öffnen/schließen
- ESC: Baumodus abbrechen
- WASD: Kamera bewegen
- Mausrad: Zoom
- Q/E: Kamera rotieren
- SPACE: Pause/Fortsetzen
- 1/2/3: Spielgeschwindigkeit ändern
"""

from ursina import Ursina, camera, color, mouse, held_keys, Vec3, time
from ursina import EditorCamera, destroy, invoke
import sys

from game.config import (
    WINDOW_TITLE, WINDOW_SIZE, TARGET_FPS,
    CAMERA_START_POSITION, CAMERA_ROTATION,
    GAME_SPEEDS
)
from game.resource_manager import ResourceManager
from game.grid import Grid
from game.building import create_building
from game.ui import GameUI


class VillageValleyGame:
    """Hauptspiel-Klasse"""

    def __init__(self, app):
        self.app = app
        self.paused = False
        self.game_speed = 1.0
        self.game_speed_index = 0

        # Initialisiere Systeme
        self.resource_manager = ResourceManager()
        self.grid = Grid()
        self.ui = GameUI(self.resource_manager)

        # Bauen-System
        self.preview_building = None
        self.buildings = []

        # Kamera Setup
        self.setup_camera()

        # Startmeldung
        self.ui.show_info("Willkommen bei Village Valley! Drücke B zum Bauen.", 5.0)

    def setup_camera(self):
        """Richtet die Kamera ein (isometrische Ansicht)"""
        camera.position = CAMERA_START_POSITION
        camera.rotation = CAMERA_ROTATION

    def update(self):
        """Update-Methode (wird jeden Frame aufgerufen)"""
        if not self.paused:
            # Kamera-Steuerung
            self.handle_camera()

            # Input-Handling
            self.handle_input()

            # UI Update
            self.ui.update()

            # Berechne Produktionsraten
            self.update_production_rates()

    def handle_camera(self):
        """Verarbeitet Kamera-Bewegung"""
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
        from ursina import mouse, held_keys

        # Baumenü Toggle
        if held_keys['b']:
            self.ui.toggle_build_menu()
            held_keys['b'] = False

        # Baumodus abbrechen
        if held_keys['escape']:
            self.cancel_building()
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

        # Bauen-Modus
        if self.ui.selected_building_type:
            self.handle_building_placement()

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
                size = building_data.get("size", (1, 1))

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
            return

        # Prüfe Position
        size = building_data.get("size", (1, 1))
        if not self.grid.is_valid_position(grid_pos[0], grid_pos[1], size):
            self.ui.show_info("Ungültige Position!", 2.0)
            return

        # Bezahle Kosten
        self.resource_manager.pay_cost(building_data["cost"])

        # Erstelle Gebäude
        world_pos = self.grid.grid_to_world(grid_pos[0], grid_pos[1])
        building = create_building(building_type, grid_pos, world_pos)

        # Registriere im Grid
        self.grid.place_building(building, grid_pos[0], grid_pos[1])
        self.buildings.append(building)

        # Füge Arbeiter hinzu wenn nötig
        workers = building_data.get("workers", 0)
        if workers > 0:
            self.resource_manager.add("workers", workers)

        self.ui.show_info(f"{building_data['name']} gebaut!", 2.0)

        # Lösche Preview
        if self.preview_building:
            destroy(self.preview_building)
            self.preview_building = None

        # Behalte Baumodus bei
        # self.ui.cancel_building()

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
