"""
Village Valley - Grid System
Grid-basiertes Bauen-System für Gebäudeplatzierung
"""

from ursina import Entity, Vec3, color, held_keys
from game.config import GRID_SIZE, TILE_SIZE, COLOR_GRASS, COLOR_GRID, GRID_HEIGHT


class Grid:
    """Verwaltet das Bau-Grid und Terrain"""

    def __init__(self):
        self.size = GRID_SIZE
        self.tile_size = TILE_SIZE
        self.grid = {}  # Speichert platzierte Gebäude: (x, z) -> Building
        self.create_terrain()
        self.create_grid_lines()

    def create_terrain(self):
        """Erstellt den Grasboden"""
        terrain_size = self.size * self.tile_size
        self.terrain = Entity(
            model='plane',
            scale=(terrain_size, 1, terrain_size),
            texture='white_cube',
            color=COLOR_GRASS,
            position=(0, GRID_HEIGHT, 0),
            collider='box'
        )

    def create_grid_lines(self):
        """Erstellt sichtbare Grid-Linien (optional)"""
        # Wird bei Bedarf implementiert - erstmal ohne sichtbare Linien
        # für cleanen minimalistischen Look
        pass

    def world_to_grid(self, world_pos: Vec3) -> tuple:
        """Konvertiert Weltkoordinaten zu Grid-Koordinaten"""
        x = int(round(world_pos.x / self.tile_size))
        z = int(round(world_pos.z / self.tile_size))
        return (x, z)

    def grid_to_world(self, grid_x: int, grid_z: int) -> Vec3:
        """Konvertiert Grid-Koordinaten zu Weltkoordinaten"""
        x = grid_x * self.tile_size
        z = grid_z * self.tile_size
        y = GRID_HEIGHT + 0.1  # Leicht über dem Boden
        return Vec3(x, y, z)

    def is_valid_position(self, grid_x: int, grid_z: int, size: tuple = (1, 1)) -> bool:
        """Prüft ob eine Position für ein Gebäude gültig ist"""
        # Prüfe ob innerhalb der Grid-Grenzen
        half_size = self.size // 2
        if not (-half_size <= grid_x < half_size and -half_size <= grid_z < half_size):
            return False

        # Prüfe für alle Tiles die das Gebäude belegt
        size_x, size_z = size
        for dx in range(size_x):
            for dz in range(size_z):
                check_pos = (grid_x + dx, grid_z + dz)
                if check_pos in self.grid:
                    return False

        return True

    def place_building(self, building, grid_x: int, grid_z: int) -> bool:
        """Platziert ein Gebäude auf dem Grid"""
        size = building.building_data.get("size", (1, 1))

        if not self.is_valid_position(grid_x, grid_z, size):
            return False

        # Registriere alle Tiles die das Gebäude belegt
        size_x, size_z = size
        for dx in range(size_x):
            for dz in range(size_z):
                self.grid[(grid_x + dx, grid_z + dz)] = building

        return True

    def remove_building(self, grid_x: int, grid_z: int):
        """Entfernt ein Gebäude vom Grid"""
        if (grid_x, grid_z) in self.grid:
            building = self.grid[(grid_x, grid_z)]
            size = building.building_data.get("size", (1, 1))

            # Entferne alle Tiles
            size_x, size_z = size
            for dx in range(size_x):
                for dz in range(size_z):
                    pos = (grid_x + dx, grid_z + dz)
                    if pos in self.grid:
                        del self.grid[pos]

            return building
        return None

    def get_building_at(self, grid_x: int, grid_z: int):
        """Gibt das Gebäude an einer Position zurück"""
        return self.grid.get((grid_x, grid_z))

    def get_all_buildings(self) -> list:
        """Gibt alle einzigartigen Gebäude zurück"""
        buildings = list(set(self.grid.values()))
        return buildings

    def clear(self):
        """Leert das Grid"""
        self.grid.clear()
