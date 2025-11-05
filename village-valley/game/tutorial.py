"""
Village Valley - Tutorial System
Interaktives Tutorial für neue Spieler
"""

from game.config import TUTORIAL_STEPS


class TutorialManager:
    """Verwaltet das Tutorial-System"""

    def __init__(self):
        self.enabled = True
        self.current_step = 0
        self.completed = False
        self.step_start_time = 0
        self.steps = TUTORIAL_STEPS.copy()

    def start(self):
        """Startet das Tutorial"""
        self.current_step = 0
        self.completed = False
        self.enabled = True

    def skip(self):
        """Überspringt das Tutorial"""
        self.completed = True
        self.enabled = False

    def get_current_step(self):
        """Gibt den aktuellen Tutorial-Schritt zurück"""
        if self.completed or not self.enabled:
            return None

        if self.current_step >= len(self.steps):
            self.complete()
            return None

        return self.steps[self.current_step]

    def check_condition(self, game) -> bool:
        """
        Prüft ob die Bedingung des aktuellen Schritts erfüllt ist

        Args:
            game: VillageValleyGame Instanz

        Returns:
            True wenn Bedingung erfüllt, False sonst
        """
        if self.completed or not self.enabled:
            return False

        step = self.get_current_step()
        if not step:
            return False

        condition = step.get("condition")
        if not condition:
            # Keine Bedingung = Zeit-basiert
            duration = step.get("duration", 0)
            if duration > 0:
                if self.step_start_time >= duration:
                    return True
            return False

        # Parse Bedingung
        return self._evaluate_condition(condition, game)

    def _evaluate_condition(self, condition: str, game) -> bool:
        """
        Wertet eine Bedingung aus

        Bedingungsformat:
        - "building_placed:house" - Gebäude wurde platziert
        - "building_count:lumberjack:2" - Anzahl Gebäude
        - "buildings_exist:farm,bakery" - Mehrere Gebäude existieren
        - "population:10" - Bevölkerung erreicht
        - "resource:wood:100" - Ressource erreicht

        Args:
            condition: Bedingungsstring
            game: VillageValleyGame Instanz

        Returns:
            True wenn erfüllt, False sonst
        """
        parts = condition.split(":")

        if parts[0] == "building_placed":
            building_type = parts[1]
            return any(b.building_type == building_type for b in game.buildings)

        elif parts[0] == "building_count":
            building_type = parts[1]
            required_count = int(parts[2])
            count = sum(1 for b in game.buildings if b.building_type == building_type)
            return count >= required_count

        elif parts[0] == "buildings_exist":
            required_buildings = parts[1].split(",")
            existing_types = set(b.building_type for b in game.buildings)
            return all(bt in existing_types for bt in required_buildings)

        elif parts[0] == "population":
            required_pop = int(parts[1])
            return game.population_manager.get_population_count() >= required_pop

        elif parts[0] == "resource":
            resource_name = parts[1]
            required_amount = int(parts[2])
            return game.resource_manager.get(resource_name) >= required_amount

        elif parts[0] == "happiness":
            required_happiness = int(parts[1])
            return game.resource_manager.get("happiness") >= required_happiness

        return False

    def advance(self):
        """Geht zum nächsten Tutorial-Schritt"""
        self.current_step += 1
        self.step_start_time = 0

        if self.current_step >= len(self.steps):
            self.complete()

    def complete(self):
        """Schließt das Tutorial ab"""
        self.completed = True
        self.enabled = False

    def update(self, dt: float, game):
        """
        Update Tutorial-System

        Args:
            dt: Delta-Zeit
            game: VillageValleyGame Instanz
        """
        if not self.enabled or self.completed:
            return

        step = self.get_current_step()
        if not step:
            return

        # Update Timer
        self.step_start_time += dt

        # Prüfe Bedingung
        if self.check_condition(game):
            # Auto-Complete?
            if step.get("auto_complete", True):
                self.advance()

    def get_highlight_building(self) -> str:
        """Gibt den Gebäudetyp zurück der hervorgehoben werden soll"""
        step = self.get_current_step()
        if step:
            return step.get("highlight")
        return None

    def is_active(self) -> bool:
        """Gibt zurück ob das Tutorial aktiv ist"""
        return self.enabled and not self.completed

    def get_progress(self) -> tuple:
        """Gibt den Fortschritt zurück (current, total)"""
        return (self.current_step, len(self.steps))

    def __str__(self):
        """String-Repräsentation"""
        if self.completed:
            return "Tutorial: Completed"
        elif not self.enabled:
            return "Tutorial: Disabled"
        else:
            return f"Tutorial: Step {self.current_step + 1}/{len(self.steps)}"
