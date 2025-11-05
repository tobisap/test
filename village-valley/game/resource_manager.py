"""
Village Valley - Resource Manager
Verwaltet alle Ressourcen, Produktion und Konsum im Spiel
"""

from game.config import STARTING_RESOURCES


class ResourceManager:
    """Zentrale Verwaltung aller Spielressourcen"""

    def __init__(self):
        self.resources = STARTING_RESOURCES.copy()
        self.production_rate = {}  # Pro-Minute-Raten
        self.consumption_rate = {}
        self._initialize_rates()

    def _initialize_rates(self):
        """Initialisiere Produktions- und Verbrauchsraten"""
        for resource in self.resources.keys():
            self.production_rate[resource] = 0
            self.consumption_rate[resource] = 0

    def add(self, resource: str, amount: int):
        """Fügt Ressourcen hinzu"""
        if resource in self.resources:
            self.resources[resource] += amount
            return True
        return False

    def remove(self, resource: str, amount: int) -> bool:
        """Entfernt Ressourcen (nur wenn genug vorhanden)"""
        if resource in self.resources and self.resources[resource] >= amount:
            self.resources[resource] -= amount
            return True
        return False

    def has(self, resource: str, amount: int) -> bool:
        """Prüft ob genug von einer Ressource vorhanden ist"""
        return self.resources.get(resource, 0) >= amount

    def can_afford(self, costs: dict) -> bool:
        """Prüft ob alle Kosten bezahlt werden können"""
        for resource, amount in costs.items():
            if not self.has(resource, amount):
                return False
        return True

    def pay_cost(self, costs: dict) -> bool:
        """Bezahlt die Kosten (nur wenn alles verfügbar)"""
        if not self.can_afford(costs):
            return False

        for resource, amount in costs.items():
            self.remove(resource, amount)
        return True

    def get(self, resource: str) -> int:
        """Gibt die Menge einer Ressource zurück"""
        return self.resources.get(resource, 0)

    def update_rates(self, production: dict, consumption: dict):
        """Aktualisiert Produktions- und Verbrauchsraten"""
        for resource, rate in production.items():
            self.production_rate[resource] = rate

        for resource, rate in consumption.items():
            self.consumption_rate[resource] = rate

    def get_net_rate(self, resource: str) -> float:
        """Gibt die Netto-Rate (Produktion - Verbrauch) zurück"""
        prod = self.production_rate.get(resource, 0)
        cons = self.consumption_rate.get(resource, 0)
        return prod - cons

    def get_all_resources(self) -> dict:
        """Gibt alle Ressourcen zurück"""
        return self.resources.copy()

    def __str__(self):
        """String-Repräsentation für Debugging"""
        return f"Resources: {self.resources}"
