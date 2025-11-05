"""
Village Valley - UI System (v0.2)
Erweiterte Benutzeroberfläche mit Tutorial, Kategorien, und mehr
"""

from ursina import Entity, Text, Button, color, Panel, destroy, Vec2, camera
from ursina import mouse, held_keys
from game.config import BUILDINGS, COLOR_UI_BG, COLOR_UI_TEXT, COLOR_UI_ACCENT


class GameUI:
    """Hauptklasse für alle UI-Elemente"""

    def __init__(self, resource_manager, tutorial_manager=None):
        self.resource_manager = resource_manager
        self.tutorial_manager = tutorial_manager

        self.hud = HUD(resource_manager)
        self.build_menu = BuildMenu()
        self.build_menu.visible = False
        self.info_panel = InfoPanel()
        self.tutorial_panel = TutorialPanel(tutorial_manager) if tutorial_manager else None
        self.save_menu = None  # Wird bei Bedarf erstellt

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

    def show_info(self, text: str, duration: float = 3.0):
        """Zeigt Informationen an"""
        self.info_panel.show(text, duration)

    def show_save_menu(self):
        """Zeigt das Speicher-Menü an"""
        if not self.save_menu:
            self.save_menu = SaveLoadMenu()
        self.save_menu.show()

    def hide_save_menu(self):
        """Versteckt das Speicher-Menü"""
        if self.save_menu:
            self.save_menu.hide()

    def update(self):
        """Update UI (wird jeden Frame aufgerufen)"""
        self.hud.update()
        if self.tutorial_panel:
            self.tutorial_panel.update()
        self.info_panel.update()


class HUD:
    """Heads-Up Display - Ressourcen und Spielinformationen"""

    def __init__(self, resource_manager):
        self.resource_manager = resource_manager

        # Hintergrund-Panel
        self.panel = Entity(
            model='quad',
            scale=(0.55, 0.2),
            color=color.rgba(255, 255, 255, 150),
            position=(-0.65, 0.43),
            parent=camera.ui
        )

        # Ressourcen-Anzeige
        self.resource_texts = {}
        self.create_resource_display()

        # Spielgeschwindigkeit und Zusatzinfo
        self.speed_text = Text(
            text="Speed: 1x",
            position=(0.72, 0.48),
            scale=1.5,
            color=COLOR_UI_TEXT,
            parent=camera.ui
        )

        # Zufriedenheits-Anzeige (größer und prominent)
        self.happiness_text = Text(
            text="😊 Zufriedenheit: 100%",
            position=(-0.85, 0.35),
            scale=1.8,
            color=color.rgb(50, 200, 50),
            parent=camera.ui
        )

    def create_resource_display(self):
        """Erstellt die Ressourcen-Anzeige"""
        # Wichtige Ressourcen die immer angezeigt werden
        important_resources = [
            ("coins", "💰"),
            ("wood", "🌲"),
            ("stone", "🪨"),
            ("planks", "🪵"),
            ("bread", "🍞"),
            ("water", "💧"),
            ("population", "👥")
        ]

        y_offset = 0.47
        x_positions = [-0.85, -0.60]  # Zwei Spalten

        for i, (resource, icon) in enumerate(important_resources):
            col = i // 4
            row = i % 4

            text = Text(
                text=f"{icon} 0",
                position=(x_positions[col], y_offset - row * 0.04),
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

            # Icon mapping
            icons = {
                "coins": "💰",
                "wood": "🌲",
                "stone": "🪨",
                "planks": "🪵",
                "bread": "🍞",
                "water": "💧",
                "population": "👥"
            }
            icon = icons.get(resource, "")

            # Zeige Rate nur wenn relevant
            if net_rate != 0 and resource != "population":
                rate_str = f" ({net_rate:+.1f}/min)"
            else:
                rate_str = ""

            text_entity.text = f"{icon} {amount}{rate_str}"

        # Zufriedenheit updaten
        happiness = self.resource_manager.get("happiness")
        self.happiness_text.text = f"😊 Zufriedenheit: {happiness}%"

        # Farbe basierend auf Zufriedenheit
        if happiness >= 75:
            self.happiness_text.color = color.rgb(50, 200, 50)  # Grün
        elif happiness >= 50:
            self.happiness_text.color = color.rgb(200, 200, 50)  # Gelb
        else:
            self.happiness_text.color = color.rgb(200, 50, 50)  # Rot


class BuildMenu:
    """Baumenü mit Kategorien"""

    def __init__(self):
        self._visible = False
        self.buttons = []
        self.category_buttons = []
        self.current_category = "all"

        # Kategorien
        self.categories = {
            "all": "Alle",
            "residential": "Wohnen",
            "food": "Nahrung",
            "resources": "Rohstoffe",
            "crafting": "Handwerk",
            "textile": "Textilien",
            "luxury": "Luxus",
            "public": "Öffentlich",
            "military": "Militär"
        }

        # Hintergrund-Panel
        self.panel = Panel(
            position=(0.45, 0),
            scale=(0.4, 0.9),
            color=color.rgba(240, 240, 240, 230),
        )
        self.panel.visible = False

        # Titel
        self.title = Text(
            text="GEBÄUDE",
            position=(0.45, 0.42),
            scale=2.5,
            color=COLOR_UI_TEXT,
            origin=(0, 0),
            parent=camera.ui
        )
        self.title.visible = False

        # Kategorie-Buttons
        self.create_category_buttons()

        # Gebäude-Buttons (werden dynamisch erstellt)
        self.create_building_buttons()

    def create_category_buttons(self):
        """Erstellt Buttons für Kategorien"""
        y_pos = 0.36
        button_width = 0.12
        x_start = 0.28

        for i, (cat_id, cat_name) in enumerate(self.categories.items()):
            if i >= 3:  # Nur erste 3 Kategorien in erster Reihe
                x_pos = x_start + (i - 3) * (button_width + 0.01)
                y_pos_adj = y_pos - 0.07
            else:
                x_pos = x_start + i * (button_width + 0.01)
                y_pos_adj = y_pos

            button = Button(
                text=cat_name,
                scale=(button_width, 0.05),
                position=(x_pos, y_pos_adj),
                color=color.rgb(200, 200, 200),
                parent=camera.ui
            )

            button.category_id = cat_id
            button.on_click = lambda cid=cat_id: self.set_category(cid)
            button.visible = False
            self.category_buttons.append(button)

    def set_category(self, category_id: str):
        """Setzt die aktuelle Kategorie"""
        self.current_category = category_id
        self.refresh_building_buttons()

    def create_building_buttons(self):
        """Erstellt Buttons für Gebäude"""
        # Buttons werden dynamisch basierend auf Kategorie erstellt
        self.refresh_building_buttons()

    def refresh_building_buttons(self):
        """Aktualisiert die Gebäude-Buttons basierend auf Kategorie"""
        # Lösche alte Buttons
        for button in self.buttons:
            destroy(button)
        self.buttons.clear()

        # Filtere Gebäude nach Kategorie
        filtered_buildings = {}
        for building_type, building_data in BUILDINGS.items():
            category = building_data.get("category", "none")
            if self.current_category == "all" or category == self.current_category:
                filtered_buildings[building_type] = building_data

        # Erstelle neue Buttons
        y_start = 0.25
        button_height = 0.10
        max_visible = 6  # Maximal 6 Buttons gleichzeitig

        for i, (building_type, building_data) in enumerate(filtered_buildings.items()):
            if i >= max_visible:
                break  # Zu viele Buttons, TODO: Scrolling

            y_pos = y_start - i * button_height

            # Button-Text mit Kosten
            cost_str = ", ".join([f"{v}{k[:2].upper()}" for k, v in building_data["cost"].items()])
            button_text = f"{building_data['name']}\n({cost_str})"

            button = Button(
                text=button_text,
                scale=(0.35, 0.09),
                position=(0.45, y_pos),
                color=building_data["color"],
                parent=camera.ui,
                highlight_color=color.brightness(building_data["color"], 1.2)
            )

            button.building_type = building_type
            button.on_click = lambda bt=building_type: self.on_building_selected(bt)
            button.visible = self._visible
            self.buttons.append(button)

    def on_building_selected(self, building_type: str):
        """Callback wenn ein Gebäude ausgewählt wird"""
        from main import game
        game.ui.select_building(building_type)
        game.sound_manager.on_button_click()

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
        for button in self.category_buttons:
            button.visible = value


class InfoPanel:
    """Informations-Panel für Nachrichten und Tooltips"""

    def __init__(self):
        self.text = Text(
            text="",
            position=(0, -0.45),
            scale=1.8,
            color=COLOR_UI_TEXT,
            origin=(0, 0),
            background=True,
            parent=camera.ui
        )
        self.text.background.color = color.rgba(255, 255, 255, 200)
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


class TutorialPanel:
    """Tutorial-Anzeige"""

    def __init__(self, tutorial_manager):
        self.tutorial_manager = tutorial_manager

        # Panel
        self.panel = Panel(
            position=(0, 0.3),
            scale=(0.6, 0.2),
            color=color.rgba(255, 230, 150, 230)
        )
        self.panel.visible = False

        # Titel
        self.title_text = Text(
            text="",
            position=(0, 0.37),
            scale=2,
            color=color.rgb(50, 50, 50),
            origin=(0, 0),
            parent=camera.ui
        )
        self.title_text.visible = False

        # Beschreibung
        self.desc_text = Text(
            text="",
            position=(0, 0.32),
            scale=1.5,
            color=color.rgb(60, 60, 60),
            origin=(0, 0),
            parent=camera.ui
        )
        self.desc_text.visible = False

        # Fortschritt
        self.progress_text = Text(
            text="",
            position=(0, 0.25),
            scale=1.2,
            color=color.rgb(100, 100, 100),
            origin=(0, 0),
            parent=camera.ui
        )
        self.progress_text.visible = False

        # Skip-Button
        self.skip_button = Button(
            text="Tutorial überspringen",
            scale=(0.2, 0.05),
            position=(0, 0.21),
            color=color.rgb(200, 100, 100),
            parent=camera.ui
        )
        self.skip_button.on_click = self.skip_tutorial
        self.skip_button.visible = False

    def update(self):
        """Update Tutorial-Anzeige"""
        if not self.tutorial_manager or not self.tutorial_manager.is_active():
            self.hide()
            return

        step = self.tutorial_manager.get_current_step()
        if step:
            self.show_step(step)
        else:
            self.hide()

    def show_step(self, step):
        """Zeigt einen Tutorial-Schritt an"""
        self.panel.visible = True
        self.title_text.visible = True
        self.desc_text.visible = True
        self.progress_text.visible = True
        self.skip_button.visible = True

        self.title_text.text = step["title"]
        self.desc_text.text = step["text"]

        current, total = self.tutorial_manager.get_progress()
        self.progress_text.text = f"Schritt {current + 1} von {total}"

    def hide(self):
        """Versteckt das Tutorial-Panel"""
        self.panel.visible = False
        self.title_text.visible = False
        self.desc_text.visible = False
        self.progress_text.visible = False
        self.skip_button.visible = False

    def skip_tutorial(self):
        """Überspringt das Tutorial"""
        if self.tutorial_manager:
            self.tutorial_manager.skip()
        self.hide()


class SaveLoadMenu:
    """Menü zum Speichern und Laden"""

    def __init__(self):
        self.visible = False

        # Panel
        self.panel = Panel(
            position=(0, 0),
            scale=(0.6, 0.7),
            color=color.rgba(240, 240, 240, 250)
        )
        self.panel.visible = False

        # Titel
        self.title = Text(
            text="SPEICHERN / LADEN",
            position=(0, 0.3),
            scale=2.5,
            color=COLOR_UI_TEXT,
            origin=(0, 0),
            parent=camera.ui
        )
        self.title.visible = False

        # Buttons
        self.buttons = []
        self.create_buttons()

    def create_buttons(self):
        """Erstellt die Save/Load Buttons"""
        y_start = 0.2

        # Save-Button
        save_btn = Button(
            text="Spiel Speichern (F5)",
            scale=(0.4, 0.08),
            position=(0, y_start),
            color=color.rgb(100, 180, 100),
            parent=camera.ui
        )
        save_btn.on_click = self.on_save
        save_btn.visible = False
        self.buttons.append(save_btn)

        # Load-Button
        load_btn = Button(
            text="Spiel Laden (F9)",
            scale=(0.4, 0.08),
            position=(0, y_start - 0.1),
            color=color.rgb(100, 150, 200),
            parent=camera.ui
        )
        load_btn.on_click = self.on_load
        load_btn.visible = False
        self.buttons.append(load_btn)

        # Close-Button
        close_btn = Button(
            text="Schließen (ESC)",
            scale=(0.4, 0.08),
            position=(0, y_start - 0.2),
            color=color.rgb(180, 180, 180),
            parent=camera.ui
        )
        close_btn.on_click = self.hide
        close_btn.visible = False
        self.buttons.append(close_btn)

    def show(self):
        """Zeigt das Menü an"""
        self.visible = True
        self.panel.visible = True
        self.title.visible = True
        for btn in self.buttons:
            btn.visible = True

    def hide(self):
        """Versteckt das Menü"""
        self.visible = False
        self.panel.visible = False
        self.title.visible = False
        for btn in self.buttons:
            btn.visible = False

    def on_save(self):
        """Speichert das Spiel"""
        from main import game
        game.save_game()
        self.hide()

    def on_load(self):
        """Lädt das Spiel"""
        from main import game
        game.load_game()
        self.hide()
