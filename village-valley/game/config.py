"""
Village Valley - Game Configuration
Zentrale Konfiguration für Spieleinstellungen, Farben und Konstanten
"""

from ursina import color

# ===== SPIEL-EINSTELLUNGEN =====
WINDOW_TITLE = "Village Valley - Prototype v0.1"
WINDOW_SIZE = (1280, 720)
TARGET_FPS = 60

# ===== GRID-SYSTEM =====
GRID_SIZE = 20  # 20x20 Grid für die Siedlung
TILE_SIZE = 2   # Größe einer Kachel in Einheiten
GRID_HEIGHT = 0.1  # Höhe des Grid-Bodens

# ===== FARB-PALETTE (Pastellfarben wie im Design) =====
COLOR_GRASS = color.rgb(180, 220, 170)  # Mintgrün für Gras
COLOR_GRID = color.rgb(200, 200, 200, 50)  # Leicht sichtbares Grid
COLOR_WATER = color.rgb(150, 200, 230)  # Himmelblau
COLOR_DIRT_PATH = color.rgb(200, 180, 150)  # Cremeweiß/Beige

# Gebäudefarben (putzig und kontrastreich)
COLOR_WOOD = color.rgb(210, 150, 100)  # Warmes Holzbraun
COLOR_STONE = color.rgb(180, 180, 190)  # Helles Steingrau
COLOR_ROOF = color.rgb(180, 80, 60)    # Terracotta-Rot

# UI-Farben
COLOR_UI_BG = color.rgba(255, 255, 255, 200)  # Heller Hintergrund
COLOR_UI_TEXT = color.rgb(40, 40, 40)  # Dunkler Text
COLOR_UI_ACCENT = color.rgb(255, 150, 80)  # Orange Akzent

# ===== GEBÄUDE-DEFINITIONEN =====
BUILDINGS = {
    "lumberjack": {
        "name": "Holzfäller",
        "cost": {"coins": 10},
        "size": (1, 1),
        "color": color.rgb(139, 90, 60),
        "production": {"wood": 1},
        "production_time": 3.0,  # Sekunden
        "workers": 1,
        "description": "Produziert Holz"
    },
    "sawmill": {
        "name": "Sägewerk",
        "cost": {"coins": 20, "wood": 5},
        "size": (2, 2),
        "color": color.rgb(160, 110, 70),
        "production": {"planks": 1},
        "consumption": {"wood": 2},
        "production_time": 5.0,
        "workers": 2,
        "description": "Verarbeitet Holz zu Brettern"
    },
    "warehouse": {
        "name": "Lagerhaus",
        "cost": {"coins": 30, "wood": 10},
        "size": (2, 2),
        "color": color.rgb(120, 100, 80),
        "storage": 100,
        "workers": 1,
        "description": "Lagert Ressourcen"
    },
    "house": {
        "name": "Hütte",
        "cost": {"coins": 15, "wood": 8},
        "size": (1, 1),
        "color": color.rgb(200, 160, 120),
        "population": 2,
        "workers": 0,
        "description": "Wohnraum für 2 Bewohner"
    },
    "well": {
        "name": "Brunnen",
        "cost": {"coins": 25, "stone": 5},
        "size": (1, 1),
        "color": color.rgb(150, 150, 160),
        "production": {"water": 1},
        "production_time": 2.0,
        "workers": 0,
        "description": "Versorgt Gebäude mit Wasser"
    }
}

# ===== START-RESSOURCEN =====
STARTING_RESOURCES = {
    "coins": 100,
    "wood": 20,
    "stone": 10,
    "planks": 0,
    "water": 0,
    "population": 0,
    "max_population": 0,
    "workers": 0,
    "available_workers": 0
}

# ===== KAMERA-EINSTELLUNGEN =====
CAMERA_START_POSITION = (0, 15, -15)
CAMERA_ROTATION = (45, 45, 0)  # Isometrisch
CAMERA_ZOOM_MIN = 10
CAMERA_ZOOM_MAX = 30
CAMERA_ZOOM_SPEED = 2

# ===== GAMEPLAY =====
AUTO_SAVE_INTERVAL = 300  # Sekunden (5 Minuten)
GAME_SPEEDS = [1.0, 2.0, 3.0]  # Spielgeschwindigkeiten
