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

        # Neue Screens (v0.3)
        self.statistics_screen = StatisticsScreen()
        self.achievements_screen = AchievementsScreen()
        self.achievement_notification = AchievementNotification()

        self.selected_building_type = None
        self.selected_building_for_upgrade = None  # Für Upgrade-Modus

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

    def show_statistics(self):
        """Zeigt den Statistiken-Bildschirm"""
        self.statistics_screen.show()

    def show_achievements(self):
        """Zeigt den Achievements-Bildschirm"""
        self.achievements_screen.show()

    def show_achievement_notification(self, achievement_id: str):
        """Zeigt eine Achievement-Benachrichtigung"""
        self.achievement_notification.show(achievement_id)

    def update(self):
        """Update UI (wird jeden Frame aufgerufen)"""
        self.hud.update()
        if self.tutorial_panel:
            self.tutorial_panel.update()
        self.info_panel.update()
        self.achievement_notification.update()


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


class StatisticsScreen:
    """Statistiken-Bildschirm"""

    def __init__(self):
        self.visible = False

        # Hintergrund-Panel
        self.panel = Panel(
            position=(0, 0),
            scale=(0.8, 0.85),
            color=color.rgba(240, 240, 240, 250)
        )
        self.panel.visible = False

        # Titel
        self.title = Text(
            text="📊 STATISTIKEN",
            position=(0, 0.4),
            scale=3,
            color=COLOR_UI_TEXT,
            origin=(0, 0),
            parent=camera.ui
        )
        self.title.visible = False

        # Statistik-Texte
        self.stat_texts = []
        self._create_stat_display()

        # Close-Button
        self.close_btn = Button(
            text="Schließen (S)",
            scale=(0.3, 0.06),
            position=(0, -0.35),
            color=color.rgb(180, 180, 180),
            parent=camera.ui
        )
        self.close_btn.on_click = self.hide
        self.close_btn.visible = False

    def _create_stat_display(self):
        """Erstellt die Statistik-Anzeige"""
        y_start = 0.3
        line_height = 0.05

        # Platzhalter für Statistiken
        for i in range(12):
            text = Text(
                text="",
                position=(-0.35, y_start - i * line_height),
                scale=1.5,
                color=COLOR_UI_TEXT,
                origin=(-1, 0),
                parent=camera.ui
            )
            text.visible = False
            self.stat_texts.append(text)

    def show(self):
        """Zeigt den Statistiken-Bildschirm"""
        self.visible = True
        self.panel.visible = True
        self.title.visible = True
        self.close_btn.visible = True

        # Aktualisiere Statistiken
        self.update_display()

        for text in self.stat_texts:
            text.visible = True

    def hide(self):
        """Versteckt den Bildschirm"""
        self.visible = False
        self.panel.visible = False
        self.title.visible = False
        self.close_btn.visible = False
        for text in self.stat_texts:
            text.visible = False

    def update_display(self):
        """Aktualisiert die Anzeige"""
        from main import game

        if not hasattr(game, 'statistics'):
            return

        summary = game.statistics.get_summary()

        # Zeige Statistiken
        i = 0
        for key, value in summary.items():
            if i < len(self.stat_texts):
                self.stat_texts[i].text = f"{key}: {value}"
                i += 1

        # Top Gebäude
        if i < len(self.stat_texts):
            self.stat_texts[i].text = "\nMeist gebaute Gebäude:"
            i += 1

        top_buildings = game.statistics.get_top_buildings(3)
        for building_type, count in top_buildings:
            if i < len(self.stat_texts):
                from game.config import BUILDINGS
                name = BUILDINGS.get(building_type, {}).get("name", building_type)
                self.stat_texts[i].text = f"  • {name}: {count}x"
                i += 1


class AchievementsScreen:
    """Achievement-Bildschirm"""

    def __init__(self):
        self.visible = False

        # Hintergrund-Panel
        self.panel = Panel(
            position=(0, 0),
            scale=(0.7, 0.8),
            color=color.rgba(240, 240, 240, 250)
        )
        self.panel.visible = False

        # Titel
        self.title = Text(
            text="🏆 ERFOLGE",
            position=(0, 0.38),
            scale=3,
            color=COLOR_UI_TEXT,
            origin=(0, 0),
            parent=camera.ui
        )
        self.title.visible = False

        # Fortschritt
        self.progress_text = Text(
            text="",
            position=(0, 0.32),
            scale=1.5,
            color=color.rgb(100, 100, 100),
            origin=(0, 0),
            parent=camera.ui
        )
        self.progress_text.visible = False

        # Achievement-Einträge
        self.achievement_entries = []
        self._create_achievement_display()

        # Close-Button
        self.close_btn = Button(
            text="Schließen (A)",
            scale=(0.25, 0.06),
            position=(0, -0.32),
            color=color.rgb(180, 180, 180),
            parent=camera.ui
        )
        self.close_btn.on_click = self.hide
        self.close_btn.visible = False

    def _create_achievement_display(self):
        """Erstellt die Achievement-Anzeige"""
        y_start = 0.25
        line_height = 0.08

        # Max 6 Achievements sichtbar
        for i in range(6):
            text = Text(
                text="",
                position=(-0.3, y_start - i * line_height),
                scale=1.3,
                color=COLOR_UI_TEXT,
                origin=(-1, 0),
                parent=camera.ui
            )
            text.visible = False
            self.achievement_entries.append(text)

    def show(self):
        """Zeigt den Achievement-Bildschirm"""
        self.visible = True
        self.panel.visible = True
        self.title.visible = True
        self.progress_text.visible = True
        self.close_btn.visible = True

        # Aktualisiere Achievements
        self.update_display()

        for entry in self.achievement_entries:
            entry.visible = True

    def hide(self):
        """Versteckt den Bildschirm"""
        self.visible = False
        self.panel.visible = False
        self.title.visible = False
        self.progress_text.visible = False
        self.close_btn.visible = False
        for entry in self.achievement_entries:
            entry.visible = False

    def update_display(self):
        """Aktualisiert die Anzeige"""
        from main import game

        if not hasattr(game, 'achievement_manager'):
            return

        achievements = game.achievement_manager.get_all_achievements()
        progress = game.achievement_manager.get_completion_percentage()

        self.progress_text.text = f"Fortschritt: {game.achievement_manager.get_unlocked_count()}/{game.achievement_manager.get_total_count()} ({progress:.0f}%)"

        # Zeige Achievements
        for i, achievement in enumerate(achievements[:6]):
            if i < len(self.achievement_entries):
                icon = achievement["icon"]
                name = achievement["name"]
                unlocked = achievement["unlocked"]

                status = "✅" if unlocked else "🔒"
                text_color = color.rgb(50, 150, 50) if unlocked else color.rgb(150, 150, 150)

                self.achievement_entries[i].text = f"{status} {icon} {name}"
                self.achievement_entries[i].color = text_color


class AchievementNotification:
    """Pop-up Benachrichtigung für Achievements"""

    def __init__(self):
        self.visible = False
        self.display_timer = 0

        # Panel
        self.panel = Panel(
            position=(0, 0.25),
            scale=(0.5, 0.15),
            color=color.rgba(255, 215, 0, 240)  # Gold
        )
        self.panel.visible = False

        # Text
        self.title_text = Text(
            text="🏆 ERFOLG FREIGESCHALTET!",
            position=(0, 0.3),
            scale=2,
            color=color.rgb(50, 50, 50),
            origin=(0, 0),
            parent=camera.ui
        )
        self.title_text.visible = False

        self.achievement_text = Text(
            text="",
            position=(0, 0.25),
            scale=1.8,
            color=color.rgb(60, 60, 60),
            origin=(0, 0),
            parent=camera.ui
        )
        self.achievement_text.visible = False

    def show(self, achievement_id: str, duration: float = 4.0):
        """Zeigt eine Achievement-Benachrichtigung"""
        from game.config import ACHIEVEMENTS

        if achievement_id in ACHIEVEMENTS:
            achievement = ACHIEVEMENTS[achievement_id]
            self.achievement_text.text = f"{achievement['icon']} {achievement['name']}"

            self.visible = True
            self.display_timer = duration
            self.panel.visible = True
            self.title_text.visible = True
            self.achievement_text.visible = True

    def update(self):
        """Update (für automatisches Ausblenden)"""
        if self.visible and self.display_timer > 0:
            from ursina import time
            self.display_timer -= time.dt
            if self.display_timer <= 0:
                self.hide()

    def hide(self):
        """Versteckt die Benachrichtigung"""
        self.visible = False
        self.panel.visible = False
        self.title_text.visible = False
        self.achievement_text.visible = False
