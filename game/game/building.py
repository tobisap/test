"""
Village Valley - Building System
Gebäude-Klassen und Produktions-Logik
"""

from ursina import Entity, color, Vec3, destroy, time
from game.config import BUILDINGS, TILE_SIZE


class Building(Entity):
    """Basis-Klasse für alle Gebäude"""

    def __init__(self, building_type: str, grid_position: tuple, **kwargs):
        self.building_type = building_type
        self.building_data = BUILDINGS[building_type].copy()
        self.grid_position = grid_position

        # Berechne Größe für das 3D-Modell
        size = self.building_data.get("size", (1, 1))
        scale_x = size[0] * TILE_SIZE * 0.8
        scale_z = size[1] * TILE_SIZE * 0.8
        scale_y = 2  # Höhe des Gebäudes

        # Erstelle die Entity
        super().__init__(
            model='cube',
            scale=(scale_x, scale_y, scale_z),
            color=self.building_data.get("color", color.white),
            collider='box',
            **kwargs
        )

        # Produktions-Tracking
        self.production_timer = 0
        self.is_producing = False
        self.production_paused = False

        # Level & Upgrade
        self.level = 1

        # Statistiken
        self.total_produced = {}

    def update(self):
        """Update-Methode (wird jeden Frame aufgerufen)"""
        if hasattr(self, 'is_producing') and self.is_producing and not self.production_paused:
            self.production_timer += time.dt

            production_time = self.building_data.get("production_time", 1.0)
            if self.production_timer >= production_time:
                self.complete_production()
                self.production_timer = 0

    def start_production(self, resource_manager):
        """Startet die Produktion"""
        # Prüfe ob Ressourcen zum Verarbeiten da sind
        consumption = self.building_data.get("consumption", {})
        if consumption:
            if not resource_manager.can_afford(consumption):
                self.is_producing = False
                return False
            resource_manager.pay_cost(consumption)

        self.is_producing = True
        return True

    def complete_production(self):
        """Schließt einen Produktionszyklus ab"""
        production = self.building_data.get("production", {})
        if production:
            from main import game  # Import hier um zirkuläre Imports zu vermeiden
            for resource, amount in production.items():
                game.resource_manager.add(resource, amount)

                # Statistik aktualisieren
                if resource not in self.total_produced:
                    self.total_produced[resource] = 0
                self.total_produced[resource] += amount

    def get_info(self) -> str:
        """Gibt Gebäude-Informationen als String zurück"""
        info = f"{self.building_data['name']}\n"
        info += f"{self.building_data['description']}\n"
        info += f"Level: {self.level}\n"

        if "production" in self.building_data:
            info += f"Produziert: {self.building_data['production']}\n"

        if "consumption" in self.building_data:
            info += f"Verbraucht: {self.building_data['consumption']}\n"

        if "workers" in self.building_data:
            info += f"Arbeiter: {self.building_data['workers']}\n"

        if self.total_produced:
            info += f"Produziert gesamt: {self.total_produced}\n"

        return info

    def pause_production(self):
        """Pausiert die Produktion"""
        self.production_paused = True

    def resume_production(self):
        """Setzt die Produktion fort"""
        self.production_paused = False

    def can_upgrade(self) -> bool:
        """Prüft ob das Gebäude upgraded werden kann"""
        from game.config import UPGRADEABLE_BUILDINGS
        return (self.building_type in UPGRADEABLE_BUILDINGS and
                self.level < 3)

    def get_upgrade_cost(self) -> dict:
        """Berechnet die Kosten für das nächste Upgrade"""
        if not self.can_upgrade():
            return {}

        from game.config import UPGRADE_DATA, BUILDINGS

        next_level = self.level + 1
        upgrade_key = f"level_{next_level}"

        if upgrade_key not in UPGRADE_DATA:
            return {}

        # Basis-Kosten des Gebäudes
        base_cost = BUILDINGS[self.building_type]["cost"]
        multiplier = UPGRADE_DATA[upgrade_key]["cost_multiplier"]

        # Berechne Upgrade-Kosten
        upgrade_cost = {}
        for resource, amount in base_cost.items():
            upgrade_cost[resource] = int(amount * multiplier)

        return upgrade_cost

    def upgrade(self, resource_manager=None) -> bool:
        """
        Upgraded das Gebäude auf das nächste Level

        Args:
            resource_manager: ResourceManager zum Bezahlen der Kosten

        Returns:
            True wenn erfolgreich, False sonst
        """
        if not self.can_upgrade():
            return False

        from game.config import UPGRADE_DATA

        # Kosten prüfen und bezahlen
        upgrade_cost = self.get_upgrade_cost()
        if resource_manager:
            if not resource_manager.can_afford(upgrade_cost):
                return False
            resource_manager.pay_cost(upgrade_cost)

        # Upgrade durchführen
        next_level = self.level + 1
        upgrade_key = f"level_{next_level}"
        upgrade_data = UPGRADE_DATA[upgrade_key]

        # Level erhöhen
        self.level = next_level

        # Visuelles Feedback
        scale_bonus = upgrade_data["scale_bonus"]
        self.scale *= scale_bonus

        # Farbe etwas heller/goldener machen
        if next_level == 2:
            self.color = color.brightness(self.color, 1.15)
        elif next_level == 3:
            self.color = color.brightness(self.color, 1.3)

        # Produktions-Bonus anwenden
        if "production" in self.building_data:
            production_bonus = upgrade_data["production_bonus"]
            for resource in self.building_data["production"]:
                self.building_data["production"][resource] = int(
                    self.building_data["production"][resource] * (1 + production_bonus)
                )

        # Geschwindigkeits-Bonus (reduzierte Produktionszeit)
        if "production_time" in self.building_data:
            speed_bonus = upgrade_data["speed_bonus"]
            self.building_data["production_time"] *= (1 - speed_bonus)

        return True

    def destroy_building(self):
        """Zerstört das Gebäude"""
        destroy(self)


class ProductionBuilding(Building):
    """Spezialisierung für Produktionsgebäude"""

    def __init__(self, building_type: str, grid_position: tuple, **kwargs):
        super().__init__(building_type, grid_position, **kwargs)

        # Starte automatische Produktion
        if "production" in self.building_data:
            self.auto_produce = True

    def update(self):
        super().update()

        # Auto-Produktion
        if hasattr(self, 'auto_produce') and self.auto_produce and not self.is_producing:
            from main import game
            self.start_production(game.resource_manager)


class ResidentialBuilding(Building):
    """Spezialisierung für Wohngebäude"""

    def __init__(self, building_type: str, grid_position: tuple, **kwargs):
        super().__init__(building_type, grid_position, **kwargs)
        self.residents = []
        self.happiness = 100

        # Füge Population hinzu
        population = self.building_data.get("population", 0)
        if population > 0:
            from main import game
            game.resource_manager.add("population", population)
            game.resource_manager.add("max_population", population)


class StorageBuilding(Building):
    """Spezialisierung für Lagergebäude"""

    def __init__(self, building_type: str, grid_position: tuple, **kwargs):
        super().__init__(building_type, grid_position, **kwargs)
        self.storage_capacity = self.building_data.get("storage", 100)
        self.stored_items = {}


def create_building(building_type: str, grid_position: tuple, world_position: Vec3):
    """Factory-Funktion zum Erstellen von Gebäuden"""
    building_data = BUILDINGS.get(building_type)

    if not building_data:
        return None

    # Wähle die richtige Klasse basierend auf dem Typ
    if "production" in building_data:
        building_class = ProductionBuilding
    elif "population" in building_data:
        building_class = ResidentialBuilding
    elif "storage" in building_data:
        building_class = StorageBuilding
    else:
        building_class = Building

    return building_class(
        building_type=building_type,
        grid_position=grid_position,
        position=world_position
    )
