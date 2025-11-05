"""
Village Valley - Save/Load System
Speichern und Laden von Spielständen
"""

import json
import os
from datetime import datetime
from game.config import SAVE_FILE_PATH, MAX_SAVE_SLOTS, AUTOSAVE_SLOT


class SaveSystem:
    """Verwaltet das Speichern und Laden von Spielständen"""

    def __init__(self):
        self.save_dir = SAVE_FILE_PATH
        self._ensure_save_directory()

    def _ensure_save_directory(self):
        """Stellt sicher dass das Speicher-Verzeichnis existiert"""
        if not os.path.exists(self.save_dir):
            os.makedirs(self.save_dir)

    def save_game(self, game_state: dict, slot: str = "manual") -> bool:
        """
        Speichert den Spielstand

        Args:
            game_state: Dictionary mit allen Spieldaten
            slot: Name des Speicherslots

        Returns:
            True wenn erfolgreich, False sonst
        """
        try:
            # Füge Metadaten hinzu
            game_state["metadata"] = {
                "save_time": datetime.now().isoformat(),
                "version": "0.2",
                "slot": slot
            }

            # Speicherpfad
            filename = f"{slot}.json"
            filepath = os.path.join(self.save_dir, filename)

            # Speichern
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(game_state, f, indent=2, ensure_ascii=False)

            print(f"[SaveSystem] Spiel gespeichert: {filepath}")
            return True

        except Exception as e:
            print(f"[SaveSystem] Fehler beim Speichern: {e}")
            return False

    def load_game(self, slot: str = "manual") -> dict:
        """
        Lädt einen Spielstand

        Args:
            slot: Name des Speicherslots

        Returns:
            Dictionary mit Spieldaten oder None
        """
        try:
            filename = f"{slot}.json"
            filepath = os.path.join(self.save_dir, filename)

            if not os.path.exists(filepath):
                print(f"[SaveSystem] Speicherstand nicht gefunden: {filepath}")
                return None

            with open(filepath, 'r', encoding='utf-8') as f:
                game_state = json.load(f)

            print(f"[SaveSystem] Spiel geladen: {filepath}")
            return game_state

        except Exception as e:
            print(f"[SaveSystem] Fehler beim Laden: {e}")
            return None

    def list_saves(self) -> list:
        """
        Gibt eine Liste aller Speicherstände zurück

        Returns:
            Liste von Dictionaries mit Speicherstand-Infos
        """
        saves = []

        if not os.path.exists(self.save_dir):
            return saves

        for filename in os.listdir(self.save_dir):
            if filename.endswith('.json'):
                filepath = os.path.join(self.save_dir, filename)
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                        metadata = data.get("metadata", {})

                        saves.append({
                            "slot": metadata.get("slot", filename.replace('.json', '')),
                            "save_time": metadata.get("save_time", "Unknown"),
                            "version": metadata.get("version", "Unknown"),
                            "population": data.get("population", 0),
                            "filename": filename
                        })
                except:
                    pass

        # Sortiere nach Zeit (neueste zuerst)
        saves.sort(key=lambda x: x["save_time"], reverse=True)
        return saves

    def delete_save(self, slot: str) -> bool:
        """
        Löscht einen Speicherstand

        Args:
            slot: Name des Speicherslots

        Returns:
            True wenn erfolgreich, False sonst
        """
        try:
            filename = f"{slot}.json"
            filepath = os.path.join(self.save_dir, filename)

            if os.path.exists(filepath):
                os.remove(filepath)
                print(f"[SaveSystem] Speicherstand gelöscht: {filepath}")
                return True
            return False

        except Exception as e:
            print(f"[SaveSystem] Fehler beim Löschen: {e}")
            return False

    def autosave(self, game_state: dict) -> bool:
        """
        Erstellt einen automatischen Speicherstand

        Args:
            game_state: Dictionary mit allen Spieldaten

        Returns:
            True wenn erfolgreich, False sonst
        """
        return self.save_game(game_state, slot=AUTOSAVE_SLOT)


def create_game_state(game) -> dict:
    """
    Erstellt ein Dictionary mit dem kompletten Spielzustand

    Args:
        game: VillageValleyGame Instanz

    Returns:
        Dictionary mit allen Spieldaten
    """
    game_state = {
        # Ressourcen
        "resources": game.resource_manager.get_all_resources(),

        # Gebäude
        "buildings": [],

        # Bevölkerung
        "population": game.population_manager.get_population_count(),
        "citizens": [],

        # Spielzeit
        "game_time": getattr(game, 'game_time', 0),

        # Tutorial-Status
        "tutorial_completed": getattr(game, 'tutorial_completed', False),
        "tutorial_step": getattr(game, 'current_tutorial_step', 0),

        # Errungenschaften
        "achievements": getattr(game, 'achievements_unlocked', [])
    }

    # Gebäude serialisieren
    for building in game.buildings:
        building_data = {
            "type": building.building_type,
            "grid_position": building.grid_position,
            "level": building.level,
            "total_produced": building.total_produced
        }
        game_state["buildings"].append(building_data)

    # Bewohner serialisieren
    for citizen in game.population_manager.citizens:
        citizen_data = {
            "id": citizen.id,
            "tier": citizen.tier,
            "happiness": citizen.happiness,
            "employed": citizen.employed
        }
        game_state["citizens"].append(citizen_data)

    return game_state


def restore_game_state(game, game_state: dict) -> bool:
    """
    Stellt den Spielzustand aus geladenen Daten wieder her

    Args:
        game: VillageValleyGame Instanz
        game_state: Dictionary mit Spieldaten

    Returns:
        True wenn erfolgreich, False sonst
    """
    try:
        # Lösche aktuellen Zustand
        for building in game.buildings[:]:
            from ursina import destroy
            destroy(building)
        game.buildings.clear()
        game.grid.clear()

        # Ressourcen wiederherstellen
        game.resource_manager.resources = game_state["resources"]

        # Gebäude wiederherstellen
        from game.building import create_building

        for building_data in game_state["buildings"]:
            grid_pos = tuple(building_data["grid_position"])
            world_pos = game.grid.grid_to_world(grid_pos[0], grid_pos[1])

            building = create_building(
                building_data["type"],
                grid_pos,
                world_pos
            )

            building.level = building_data.get("level", 1)
            building.total_produced = building_data.get("total_produced", {})

            game.grid.place_building(building, grid_pos[0], grid_pos[1])
            game.buildings.append(building)

        # Bevölkerung wiederherstellen
        game.population_manager.citizens.clear()

        from game.population import Citizen
        for citizen_data in game_state["citizens"]:
            citizen = Citizen(citizen_data["id"])
            citizen.tier = citizen_data["tier"]
            citizen.happiness = citizen_data["happiness"]
            citizen.employed = citizen_data["employed"]
            game.population_manager.citizens.append(citizen)

        # Spielzeit und Tutorial
        game.game_time = game_state.get("game_time", 0)
        game.tutorial_completed = game_state.get("tutorial_completed", False)
        game.current_tutorial_step = game_state.get("tutorial_step", 0)

        # Errungenschaften
        game.achievements_unlocked = game_state.get("achievements", [])

        print("[SaveSystem] Spielstand erfolgreich wiederhergestellt")
        return True

    except Exception as e:
        print(f"[SaveSystem] Fehler beim Wiederherstellen: {e}")
        import traceback
        traceback.print_exc()
        return False
