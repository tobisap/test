"""
Village Valley - Achievement System
Verwaltet Erfolge und Freischaltungen
"""

from game.config import ACHIEVEMENTS
from ursina import invoke


class AchievementManager:
    """Verwaltet alle Achievements im Spiel"""

    def __init__(self):
        self.unlocked = []  # Liste von Achievement-IDs
        self.progress = {}   # Fortschritt für Achievements
        self.notification_queue = []  # Warteschlange für Benachrichtigungen

    def check_achievements(self, game):
        """
        Prüft alle Achievements und gibt neu freigeschaltete zurück

        Args:
            game: VillageValleyGame Instanz

        Returns:
            Liste neu freigeschalteter Achievement-IDs
        """
        newly_unlocked = []

        for achievement_id, achievement_data in ACHIEVEMENTS.items():
            # Bereits freigeschaltet?
            if achievement_id in self.unlocked:
                continue

            # Prüfe Bedingung
            if self._check_condition(achievement_data["condition"], game):
                self.unlock(achievement_id)
                newly_unlocked.append(achievement_id)

        return newly_unlocked

    def _check_condition(self, condition: str, game) -> bool:
        """
        Prüft ob eine Achievement-Bedingung erfüllt ist

        Format:
        - "population:10" - Bevölkerung erreicht
        - "produced:bread:100" - Ressource produziert
        - "building_count_category:production:20" - Anzahl Gebäude einer Kategorie
        - "happiness:90:300" - Glück für X Sekunden
        """
        parts = condition.split(":")

        if parts[0] == "population":
            required = int(parts[1])
            return game.population_manager.get_population_count() >= required

        elif parts[0] == "produced":
            resource = parts[1]
            required = int(parts[2])
            total = game.statistics.get_stat("production_by_resource", {}).get(resource, 0)
            return total >= required

        elif parts[0] == "building_count_category":
            category = parts[1]
            required = int(parts[2])
            count = sum(1 for b in game.buildings
                       if b.building_data.get("category") == category)
            return count >= required

        elif parts[0] == "happiness":
            required_happiness = int(parts[1])
            duration = int(parts[2])

            # Tracking für Glücks-Duration
            if "happiness_duration" not in self.progress:
                self.progress["happiness_duration"] = 0

            current_happiness = game.resource_manager.get("happiness")
            if current_happiness >= required_happiness:
                self.progress["happiness_duration"] += 1  # Sekunden
            else:
                self.progress["happiness_duration"] = 0

            return self.progress["happiness_duration"] >= duration

        elif parts[0] == "buildings_built":
            required = int(parts[1])
            total = game.statistics.get_stat("total_buildings_built", 0)
            return total >= required

        elif parts[0] == "buildings_upgraded":
            required = int(parts[1])
            total = game.statistics.get_stat("total_buildings_upgraded", 0)
            return total >= required

        return False

    def unlock(self, achievement_id: str):
        """
        Schaltet ein Achievement frei

        Args:
            achievement_id: ID des Achievements
        """
        if achievement_id not in self.unlocked:
            self.unlocked.append(achievement_id)
            self.notification_queue.append(achievement_id)
            print(f"[Achievement] Freigeschaltet: {ACHIEVEMENTS[achievement_id]['name']}")

    def is_unlocked(self, achievement_id: str) -> bool:
        """Prüft ob ein Achievement freigeschaltet ist"""
        return achievement_id in self.unlocked

    def get_unlocked_count(self) -> int:
        """Gibt die Anzahl freigeschalteter Achievements zurück"""
        return len(self.unlocked)

    def get_total_count(self) -> int:
        """Gibt die Gesamtanzahl der Achievements zurück"""
        return len(ACHIEVEMENTS)

    def get_completion_percentage(self) -> float:
        """Gibt den Fortschritt in Prozent zurück"""
        if self.get_total_count() == 0:
            return 100.0
        return (self.get_unlocked_count() / self.get_total_count()) * 100

    def get_next_notification(self) -> str:
        """Holt die nächste Benachrichtigung aus der Warteschlange"""
        if self.notification_queue:
            return self.notification_queue.pop(0)
        return None

    def get_all_achievements(self) -> list:
        """
        Gibt alle Achievements mit Status zurück

        Returns:
            Liste von Dictionaries mit Achievement-Daten
        """
        achievements = []
        for achievement_id, data in ACHIEVEMENTS.items():
            achievements.append({
                "id": achievement_id,
                "name": data["name"],
                "description": data["description"],
                "icon": data["icon"],
                "unlocked": achievement_id in self.unlocked
            })
        return achievements

    def save_state(self) -> dict:
        """Gibt den Zustand zum Speichern zurück"""
        return {
            "unlocked": self.unlocked.copy(),
            "progress": self.progress.copy()
        }

    def load_state(self, state: dict):
        """Lädt den Zustand"""
        self.unlocked = state.get("unlocked", [])
        self.progress = state.get("progress", {})

    def __str__(self):
        """String-Repräsentation"""
        return f"Achievements: {self.get_unlocked_count()}/{self.get_total_count()} ({self.get_completion_percentage():.1f}%)"
