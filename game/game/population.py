"""
Village Valley - Population System
Verwaltet Bewohner, ihre Bedürfnisse und Zufriedenheit
"""

from game.config import POPULATION_TIERS, HAPPINESS_MODIFIERS
import time


class Citizen:
    """Repräsentiert einen einzelnen Bewohner"""

    def __init__(self, citizen_id: int):
        self.id = citizen_id
        self.tier = "settler"  # settler, citizen, patrician
        self.happiness = 100
        self.needs_timer = {}
        self.employed = False
        self.home = None

        # Initialisiere Need-Timer
        self._init_needs_timers()

    def _init_needs_timers(self):
        """Initialisiert die Timer für Bedürfnisse"""
        tier_data = POPULATION_TIERS[self.tier]
        for need, data in tier_data["needs"].items():
            self.needs_timer[need] = 0

    def update(self, dt: float, resource_manager):
        """Update Bewohner (Bedürfnisse, Zufriedenheit)"""
        tier_data = POPULATION_TIERS[self.tier]

        # Update Bedürfnis-Timer
        for need, data in tier_data["needs"].items():
            self.needs_timer[need] += dt

            # Prüfe ob Bedürfnis erfüllt werden muss
            if self.needs_timer[need] >= data["interval"]:
                if resource_manager.has(need, data["amount"]):
                    # Bedürfnis erfüllt
                    resource_manager.remove(need, data["amount"])
                    self.happiness = min(100, self.happiness + HAPPINESS_MODIFIERS["need_fulfilled"])
                    self.needs_timer[need] = 0
                else:
                    # Bedürfnis nicht erfüllt
                    self.happiness = max(0, self.happiness + HAPPINESS_MODIFIERS["need_missing"])

        # Arbeitslosigkeit
        if not self.employed:
            self.happiness = max(0, self.happiness + HAPPINESS_MODIFIERS["unemployed"] * dt)

        # Natürlicher Glücks-Verfall wenn unzufrieden
        if self.happiness < 50:
            self.happiness = max(0, self.happiness - HAPPINESS_MODIFIERS["decay_rate"] * dt)

        # Tier-Upgrade basierend auf Glück
        self._check_tier_upgrade()

    def _check_tier_upgrade(self):
        """Prüft ob der Bewohner aufsteigen kann"""
        current_tier_index = list(POPULATION_TIERS.keys()).index(self.tier)

        # Kann aufsteigen?
        if current_tier_index < len(POPULATION_TIERS) - 1:
            next_tier = list(POPULATION_TIERS.keys())[current_tier_index + 1]
            threshold = POPULATION_TIERS[next_tier]["happiness_threshold"]

            if self.happiness >= threshold:
                self.tier = next_tier
                self._init_needs_timers()

        # Kann absteigen?
        if current_tier_index > 0:
            current_threshold = POPULATION_TIERS[self.tier]["happiness_threshold"]
            if self.happiness < current_threshold - 10:  # Hysterese
                prev_tier = list(POPULATION_TIERS.keys())[current_tier_index - 1]
                self.tier = prev_tier
                self._init_needs_timers()

    def get_tax_income(self) -> float:
        """Gibt das Steuer-Einkommen dieses Bewohners zurück"""
        tier_data = POPULATION_TIERS[self.tier]
        return tier_data["tax_rate"] / 60.0  # Pro Sekunde

    def get_tier_name(self) -> str:
        """Gibt den Namen der Bevölkerungsstufe zurück"""
        return POPULATION_TIERS[self.tier]["name"]


class PopulationManager:
    """Verwaltet alle Bewohner der Siedlung"""

    def __init__(self, resource_manager):
        self.resource_manager = resource_manager
        self.citizens = []
        self.next_citizen_id = 0

    def add_citizen(self, count: int = 1):
        """Fügt neue Bewohner hinzu"""
        for _ in range(count):
            citizen = Citizen(self.next_citizen_id)
            self.citizens.append(citizen)
            self.next_citizen_id += 1

    def remove_citizen(self, count: int = 1):
        """Entfernt Bewohner (Auswanderung)"""
        for _ in range(min(count, len(self.citizens))):
            if self.citizens:
                self.citizens.pop()

    def update(self, dt: float):
        """Update alle Bewohner"""
        if not self.citizens:
            return

        # Update jeden Bewohner
        for citizen in self.citizens:
            citizen.update(dt, self.resource_manager)

        # Steuer-Einkommen sammeln
        total_tax = sum(c.get_tax_income() * dt for c in self.citizens)
        if total_tax > 0:
            self.resource_manager.add("coins", int(total_tax))

        # Durchschnittliche Zufriedenheit berechnen
        avg_happiness = self.get_average_happiness()
        self.resource_manager.resources["happiness"] = int(avg_happiness)

        # Auswanderung bei sehr unglücklichen Bewohnern
        self._check_emigration()

    def _check_emigration(self):
        """Prüft ob Bewohner auswandern (bei sehr niedrigem Glück)"""
        unhappy_citizens = [c for c in self.citizens if c.happiness < 20]

        # Alle 60 Sekunden wandert ein sehr unglücklicher Bewohner aus
        if unhappy_citizens and len(unhappy_citizens) > len(self.citizens) * 0.3:
            # Mehr als 30% unglücklich? Auswanderung!
            if hasattr(self, '_emigration_timer'):
                self._emigration_timer += 1
                if self._emigration_timer >= 60:
                    self.remove_citizen(1)
                    self._emigration_timer = 0
            else:
                self._emigration_timer = 0

    def get_average_happiness(self) -> float:
        """Gibt die durchschnittliche Zufriedenheit zurück"""
        if not self.citizens:
            return 100.0
        return sum(c.happiness for c in self.citizens) / len(self.citizens)

    def get_tier_distribution(self) -> dict:
        """Gibt die Verteilung der Bevölkerungsstufen zurück"""
        distribution = {"settler": 0, "citizen": 0, "patrician": 0}
        for citizen in self.citizens:
            distribution[citizen.tier] += 1
        return distribution

    def get_population_count(self) -> int:
        """Gibt die Gesamtbevölkerung zurück"""
        return len(self.citizens)

    def apply_happiness_bonus(self, bonus: int, radius: float, source_position):
        """Wendet einen Glücks-Bonus auf Bewohner in Reichweite an"""
        # Vereinfachte Version: Alle Bewohner profitieren
        # In einer komplexeren Version würde man die Position prüfen
        for citizen in self.citizens:
            citizen.happiness = min(100, citizen.happiness + bonus)

    def get_needs_status(self) -> dict:
        """Gibt den Status aller Bedürfnisse zurück"""
        needs_status = {}

        for citizen in self.citizens:
            tier_data = POPULATION_TIERS[citizen.tier]
            for need in tier_data["needs"].keys():
                if need not in needs_status:
                    needs_status[need] = {"required": 0, "fulfilled": 0}
                needs_status[need]["required"] += 1

        # Prüfe Verfügbarkeit
        for need, status in needs_status.items():
            available = self.resource_manager.get(need)
            status["fulfilled"] = min(status["required"], available)

        return needs_status

    def __str__(self):
        """String-Repräsentation"""
        return f"Population: {len(self.citizens)}, Avg Happiness: {self.get_average_happiness():.1f}%"
