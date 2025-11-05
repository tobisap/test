"""
Village Valley - UI System
Benutzeroberfläche: HUD, Baumenü, Tooltips
"""

from ursina import Entity, Text, Button, color, ButtonList, Panel, destroy
from ursina import mouse, held_keys, Vec2
from game.config import BUILDINGS, COLOR_UI_BG, COLOR_UI_TEXT, COLOR_UI_ACCENT


class GameUI:
    """Hauptklasse für alle UI-Elemente"""

    def __init__(self, resource_manager):
        self.resource_manager = resource_manager
        self.hud = HUD(resource_manager)
        self.build_menu = BuildMenu()
        self.build_menu.visible = False
        self.info_panel = InfoPanel()
        self.selected_building_type = None

    def toggle_build_menu(self):
        """Öffnet/Schließt das Baumenü"""
        self.build_menu.visible = not self.build_menu.visible

    def select_building(self, building_type: str):
        """Wählt einen Gebäudetyp zum Bauen aus"""
        self.selected_building_type = building_type
        self.build_menu.visible = False

    def cancel_building(self):
        """Bricht den Baumodus ab"""
        self.selected_building_type = None

    def show_info(self, text: str):
        """Zeigt Informationen an"""
        self.info_panel.show(text)

    def update(self):
        """Update UI (wird jeden Frame aufgerufen)"""
        self.hud.update()


class HUD:
    """Heads-Up Display - Ressourcen und Spielinformationen"""

    def __init__(self, resource_manager):
        self.resource_manager = resource_manager

        # Hintergrund-Panel
        self.panel = Entity(
            model='quad',
            scale=(0.5, 0.15),
            color=color.rgba(255, 255, 255, 150),
            position=(-0.65, 0.43),
            parent=camera.ui
        )

        # Ressourcen-Anzeige
        self.resource_texts = {}
        self.create_resource_display()

        # Spielgeschwindigkeit und Pause
        self.speed_text = Text(
            text="Speed: 1x",
            position=(0.75, 0.48),
            scale=1.5,
            color=COLOR_UI_TEXT,
            parent=camera.ui
        )

    def create_resource_display(self):
        """Erstellt die Ressourcen-Anzeige"""
        important_resources = ["coins", "wood", "stone", "planks", "population", "available_workers"]
        y_offset = 0.47

        for i, resource in enumerate(important_resources):
            text = Text(
                text=f"{resource.capitalize()}: 0",
                position=(-0.85, y_offset - i * 0.04),
                scale=1.2,
                color=COLOR_UI_TEXT,
                parent=camera.ui
            )
            self.resource_texts[resource] = text

    def update(self):
        """Aktualisiert die Ressourcen-Anzeige"""
        for resource, text_entity in self.resource_texts.items():
            amount = self.resource_manager.get(resource)
            net_rate = self.resource_manager.get_net_rate(resource)

            # Zeige Rate nur wenn relevant
            if net_rate != 0:
                rate_str = f" ({net_rate:+.1f}/min)"
            else:
                rate_str = ""

            text_entity.text = f"{resource.capitalize()}: {amount}{rate_str}"


class BuildMenu:
    """Baumenü mit allen verfügbaren Gebäuden"""

    def __init__(self):
        self.visible = False
        self.buttons = []

        # Hintergrund-Panel
        self.panel = Panel(
            position=(0.5, 0),
            scale=(0.3, 0.9),
            color=color.rgba(240, 240, 240, 230),
        )
        self.panel.visible = False

        # Titel
        self.title = Text(
            text="GEBÄUDE",
            position=(0.5, 0.42),
            scale=2,
            color=COLOR_UI_TEXT,
            origin=(0, 0),
            parent=camera.ui
        )
        self.title.visible = False

        # Erstelle Buttons für alle Gebäude
        self.create_building_buttons()

    def create_building_buttons(self):
        """Erstellt Buttons für alle Gebäudetypen"""
        y_start = 0.35
        button_height = 0.12

        for i, (building_type, building_data) in enumerate(BUILDINGS.items()):
            y_pos = y_start - i * button_height

            # Button-Text mit Kosten
            cost_str = ", ".join([f"{v}{k[0].upper()}" for k, v in building_data["cost"].items()])
            button_text = f"{building_data['name']}\n({cost_str})"

            button = Button(
                text=button_text,
                scale=(0.25, 0.1),
                position=(0.5, y_pos),
                color=building_data["color"],
                parent=camera.ui
            )

            # Speichere building_type für den Callback
            button.building_type = building_type

            # Callback für Button-Klick
            button.on_click = lambda bt=building_type: self.on_building_selected(bt)

            button.visible = False
            self.buttons.append(button)

    def on_building_selected(self, building_type: str):
        """Callback wenn ein Gebäude ausgewählt wird"""
        from main import game
        game.ui.select_building(building_type)

    @property
    def visible(self):
        return self._visible

    @visible.setter
    def visible(self, value):
        self._visible = value
        self.panel.visible = value
        self.title.visible = value
        for button in self.buttons:
            button.visible = value


class InfoPanel:
    """Informations-Panel für Nachrichten und Tooltips"""

    def __init__(self):
        self.text = Text(
            text="",
            position=(0, -0.45),
            scale=1.5,
            color=COLOR_UI_TEXT,
            origin=(0, 0),
            background=True,
            parent=camera.ui
        )
        self.text.visible = False
        self.display_time = 0

    def show(self, message: str, duration: float = 3.0):
        """Zeigt eine Nachricht für eine bestimmte Zeit"""
        self.text.text = message
        self.text.visible = True
        self.display_time = duration

    def update(self):
        """Update (für automatisches Ausblenden)"""
        if self.text.visible and self.display_time > 0:
            from ursina import time
            self.display_time -= time.dt
            if self.display_time <= 0:
                self.text.visible = False


# Importiere camera aus ursina wenn das Modul geladen wird
from ursina import camera
