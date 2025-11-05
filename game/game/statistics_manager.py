"""
Village Valley - Statistics Manager
Sammelt und verwaltet Spielstatistiken
"""

from game.config import STATISTICS_TRACKED


class StatisticsManager:
    """Verwaltet alle Spielstatistiken"""

    def __init__(self):
        self.stats = self._initialize_stats()

    def _initialize_stats(self) -> dict:
        """Initialisiert alle Statistiken mit Standardwerten"""
        stats = {}

        for stat_name in STATISTICS_TRACKED:
            if stat_name.endswith("_by_type") or stat_name.endswith("_by_resource"):
                stats[stat_name] = {}
            else:
                stats[stat_name] = 0

        return stats

    def increment(self, stat_name: str, amount: int = 1):
        """
        Erhöht einen Statistik-Wert

        Args:
            stat_name: Name der Statistik
            amount: Menge um die erhöht wird
        """
        if stat_name in self.stats:
            if isinstance(self.stats[stat_name], dict):
                # Dictionary-Statistik, kann nicht direkt inkrementiert werden
                print(f"[Stats] Warning: {stat_name} ist ein Dictionary")
            else:
                self.stats[stat_name] += amount

    def increment_by_key(self, stat_name: str, key: str, amount: int = 1):
        """
        Erhöht einen Wert in einer Dictionary-Statistik

        Args:
            stat_name: Name der Statistik
            key: Schlüssel im Dictionary
            amount: Menge
        """
        if stat_name in self.stats and isinstance(self.stats[stat_name], dict):
            if key not in self.stats[stat_name]:
                self.stats[stat_name][key] = 0
            self.stats[stat_name][key] += amount

    def set_stat(self, stat_name: str, value):
        """Setzt einen Statistik-Wert direkt"""
        if stat_name in self.stats:
            self.stats[stat_name] = value

    def get_stat(self, stat_name: str, default=None):
        """Holt einen Statistik-Wert"""
        return self.stats.get(stat_name, default)

    def update_peak(self, stat_name: str, current_value: int):
        """
        Aktualisiert einen Peak-Wert (Maximum)

        Args:
            stat_name: Name der Peak-Statistik
            current_value: Aktueller Wert
        """
        if stat_name in self.stats:
            if current_value > self.stats[stat_name]:
                self.stats[stat_name] = current_value

    def track_building_built(self, building_type: str):
        """Trackt ein gebautes Gebäude"""
        self.increment("total_buildings_built")
        self.increment_by_key("buildings_by_type", building_type)

    def track_building_upgraded(self, building_type: str):
        """Trackt ein upgegradetes Gebäude"""
        self.increment("total_buildings_upgraded")

    def track_production(self, resource: str, amount: int):
        """Trackt produzierte Ressourcen"""
        self.increment("total_resources_produced", amount)
        self.increment_by_key("production_by_resource", resource, amount)

    def track_consumption(self, resource: str, amount: int):
        """Trackt verbrauchte Ressourcen"""
        self.increment("total_resources_consumed", amount)

    def track_coins_earned(self, amount: int):
        """Trackt verdiente Münzen"""
        self.increment("total_coins_earned", amount)

    def track_coins_spent(self, amount: int):
        """Trackt ausgegebene Münzen"""
        self.increment("total_coins_spent", amount)

    def update_peaks(self, population: int, happiness: int):
        """Aktualisiert Peak-Werte für Bevölkerung und Glück"""
        self.update_peak("peak_population", population)
        self.update_peak("peak_happiness", happiness)

    def add_playtime(self, seconds: float):
        """Fügt Spielzeit hinzu"""
        self.increment("total_playtime", int(seconds))

    def get_summary(self) -> dict:
        """
        Gibt eine Zusammenfassung aller Statistiken zurück

        Returns:
            Dictionary mit formatierten Statistiken
        """
        summary = {}

        # Grundstatistiken
        summary["Gebäude gebaut"] = self.get_stat("total_buildings_built", 0)
        summary["Gebäude upgraded"] = self.get_stat("total_buildings_upgraded", 0)
        summary["Ressourcen produziert"] = self.get_stat("total_resources_produced", 0)
        summary["Münzen verdient"] = self.get_stat("total_coins_earned", 0)
        summary["Münzen ausgegeben"] = self.get_stat("total_coins_spent", 0)
        summary["Peak Bevölkerung"] = self.get_stat("peak_population", 0)
        summary["Peak Zufriedenheit"] = self.get_stat("peak_happiness", 0)

        # Spielzeit formatieren
        total_seconds = self.get_stat("total_playtime", 0)
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        summary["Spielzeit"] = f"{hours}h {minutes}m"

        return summary

    def get_top_buildings(self, limit: int = 5) -> list:
        """
        Gibt die am häufigsten gebauten Gebäude zurück

        Args:
            limit: Maximale Anzahl

        Returns:
            Liste von (building_type, count) Tupeln
        """
        buildings_by_type = self.get_stat("buildings_by_type", {})
        sorted_buildings = sorted(buildings_by_type.items(), key=lambda x: x[1], reverse=True)
        return sorted_buildings[:limit]

    def get_top_resources(self, limit: int = 5) -> list:
        """
        Gibt die am meisten produzierten Ressourcen zurück

        Args:
            limit: Maximale Anzahl

        Returns:
            Liste von (resource, amount) Tupeln
        """
        production_by_resource = self.get_stat("production_by_resource", {})
        sorted_resources = sorted(production_by_resource.items(), key=lambda x: x[1], reverse=True)
        return sorted_resources[:limit]

    def save_state(self) -> dict:
        """Gibt den Zustand zum Speichern zurück"""
        return self.stats.copy()

    def load_state(self, state: dict):
        """Lädt den Zustand"""
        self.stats = state

    def reset(self):
        """Setzt alle Statistiken zurück"""
        self.stats = self._initialize_stats()

    def __str__(self):
        """String-Repräsentation"""
        return f"Statistics: {len(self.stats)} tracked metrics"
