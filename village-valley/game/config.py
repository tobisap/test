"""
Village Valley - Game Configuration
Zentrale Konfiguration für Spieleinstellungen, Farben und Konstanten
"""

from ursina import color

# ===== SPIEL-EINSTELLUNGEN =====
WINDOW_TITLE = "Village Valley - v0.3"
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
    },

    # ===== NAHRUNGSPRODUKTION =====
    "farm": {
        "name": "Bauernhof",
        "cost": {"coins": 25, "wood": 10},
        "size": (2, 2),
        "color": color.rgb(220, 200, 100),
        "production": {"wheat": 2},
        "production_time": 8.0,
        "workers": 2,
        "description": "Produziert Weizen",
        "category": "food"
    },
    "mill": {
        "name": "Mühle",
        "cost": {"coins": 40, "wood": 15, "stone": 10},
        "size": (2, 2),
        "color": color.rgb(200, 190, 180),
        "production": {"flour": 2},
        "consumption": {"wheat": 3},
        "production_time": 6.0,
        "workers": 1,
        "description": "Mahlt Weizen zu Mehl",
        "category": "food"
    },
    "bakery": {
        "name": "Bäckerei",
        "cost": {"coins": 50, "wood": 20, "stone": 5},
        "size": (2, 1),
        "color": color.rgb(230, 180, 120),
        "production": {"bread": 3},
        "consumption": {"flour": 2, "water": 1},
        "production_time": 5.0,
        "workers": 2,
        "description": "Backt Brot aus Mehl",
        "category": "food"
    },
    "fishing_hut": {
        "name": "Fischhütte",
        "cost": {"coins": 30, "wood": 15},
        "size": (1, 1),
        "color": color.rgb(100, 150, 180),
        "production": {"fish": 1},
        "production_time": 7.0,
        "workers": 1,
        "description": "Fängt Fische",
        "category": "food"
    },
    "smokehouse": {
        "name": "Räucherei",
        "cost": {"coins": 35, "wood": 20, "stone": 5},
        "size": (1, 1),
        "color": color.rgb(120, 100, 90),
        "production": {"smoked_fish": 1},
        "consumption": {"fish": 2, "wood": 1},
        "production_time": 6.0,
        "workers": 1,
        "description": "Räuchert Fisch",
        "category": "food"
    },
    "hunters_lodge": {
        "name": "Jäger-Hütte",
        "cost": {"coins": 35, "wood": 15},
        "size": (1, 1),
        "color": color.rgb(140, 110, 80),
        "production": {"meat": 1},
        "production_time": 10.0,
        "workers": 1,
        "description": "Jagt Wild",
        "category": "food"
    },
    "butcher": {
        "name": "Metzger",
        "cost": {"coins": 45, "wood": 20, "stone": 5},
        "size": (1, 1),
        "color": color.rgb(180, 100, 100),
        "production": {"sausage": 2},
        "consumption": {"meat": 2},
        "production_time": 5.0,
        "workers": 1,
        "description": "Verarbeitet Fleisch zu Würsten",
        "category": "food"
    },

    # ===== ROHSTOFF-GEWINNUNG =====
    "quarry": {
        "name": "Steinbruch",
        "cost": {"coins": 40, "wood": 15},
        "size": (2, 2),
        "color": color.rgb(140, 140, 145),
        "production": {"stone": 2},
        "production_time": 5.0,
        "workers": 2,
        "description": "Gewinnt Stein",
        "category": "resources"
    },
    "mine": {
        "name": "Mine",
        "cost": {"coins": 80, "wood": 30, "stone": 20},
        "size": (2, 2),
        "color": color.rgb(100, 100, 110),
        "production": {"iron_ore": 1},
        "production_time": 10.0,
        "workers": 3,
        "description": "Fördert Eisenerz",
        "category": "resources"
    },
    "smelter": {
        "name": "Schmelze",
        "cost": {"coins": 100, "wood": 20, "stone": 40},
        "size": (2, 2),
        "color": color.rgb(180, 90, 60),
        "production": {"iron_bar": 1},
        "consumption": {"iron_ore": 2, "wood": 2},
        "production_time": 8.0,
        "workers": 2,
        "description": "Schmilzt Erz zu Barren",
        "category": "resources"
    },

    # ===== HANDWERK =====
    "toolmaker": {
        "name": "Werkzeugmacher",
        "cost": {"coins": 60, "wood": 25, "stone": 10},
        "size": (1, 1),
        "color": color.rgb(160, 140, 120),
        "production": {"tools": 1},
        "consumption": {"wood": 2, "iron_bar": 1},
        "production_time": 7.0,
        "workers": 2,
        "description": "Stellt Werkzeuge her",
        "category": "crafting"
    },
    "blacksmith": {
        "name": "Schmied",
        "cost": {"coins": 80, "wood": 20, "stone": 30},
        "size": (2, 1),
        "color": color.rgb(100, 90, 85),
        "production": {"weapons": 1},
        "consumption": {"iron_bar": 2, "wood": 1},
        "production_time": 10.0,
        "workers": 2,
        "description": "Schmiedet Waffen",
        "category": "crafting"
    },

    # ===== TEXTILIEN =====
    "sheep_farm": {
        "name": "Schaffarm",
        "cost": {"coins": 50, "wood": 20},
        "size": (2, 2),
        "color": color.rgb(240, 240, 230),
        "production": {"wool": 1},
        "production_time": 12.0,
        "workers": 2,
        "description": "Züchtet Schafe für Wolle",
        "category": "textile"
    },
    "weaver": {
        "name": "Weberei",
        "cost": {"coins": 60, "wood": 25, "stone": 5},
        "size": (2, 1),
        "color": color.rgb(200, 190, 220),
        "production": {"cloth": 1},
        "consumption": {"wool": 2},
        "production_time": 8.0,
        "workers": 2,
        "description": "Webt Stoff aus Wolle",
        "category": "textile"
    },
    "tailor": {
        "name": "Schneiderei",
        "cost": {"coins": 70, "wood": 30, "planks": 10},
        "size": (1, 1),
        "color": color.rgb(210, 180, 200),
        "production": {"clothes": 1},
        "consumption": {"cloth": 2},
        "production_time": 6.0,
        "workers": 2,
        "description": "Schneidert Kleidung",
        "category": "textile"
    },

    # ===== LUXUSGÜTER =====
    "brewery": {
        "name": "Brauerei",
        "cost": {"coins": 90, "wood": 30, "stone": 20},
        "size": (2, 2),
        "color": color.rgb(200, 160, 100),
        "production": {"beer": 2},
        "consumption": {"wheat": 3, "water": 2},
        "production_time": 10.0,
        "workers": 2,
        "description": "Braut Bier",
        "category": "luxury"
    },

    # ===== WOHNGEBÄUDE =====
    "wooden_house": {
        "name": "Holzhaus",
        "cost": {"coins": 40, "wood": 20, "planks": 10},
        "size": (1, 1),
        "color": color.rgb(180, 140, 100),
        "population": 4,
        "workers": 0,
        "description": "Wohnraum für 4 Bewohner",
        "category": "residential"
    },
    "stone_house": {
        "name": "Steinhaus",
        "cost": {"coins": 80, "wood": 15, "stone": 30, "planks": 15},
        "size": (2, 2),
        "color": color.rgb(160, 160, 170),
        "population": 6,
        "workers": 0,
        "description": "Wohnraum für 6 Bewohner",
        "category": "residential"
    },

    # ===== ÖFFENTLICHE GEBÄUDE =====
    "market": {
        "name": "Marktplatz",
        "cost": {"coins": 100, "wood": 40, "stone": 30},
        "size": (3, 3),
        "color": color.rgb(220, 200, 180),
        "workers": 2,
        "happiness_bonus": 15,
        "radius": 8,
        "description": "Erhöht Zufriedenheit in der Umgebung",
        "category": "public"
    },
    "tavern": {
        "name": "Taverne",
        "cost": {"coins": 80, "wood": 35, "planks": 20},
        "size": (2, 1),
        "color": color.rgb(190, 150, 100),
        "consumption": {"beer": 1},
        "workers": 1,
        "happiness_bonus": 20,
        "radius": 6,
        "production_time": 15.0,
        "description": "Erhöht Zufriedenheit, verbraucht Bier",
        "category": "public"
    },
    "fountain": {
        "name": "Springbrunnen",
        "cost": {"coins": 50, "stone": 25},
        "size": (1, 1),
        "color": color.rgb(140, 180, 220),
        "workers": 0,
        "happiness_bonus": 10,
        "radius": 5,
        "description": "Dekorativer Brunnen, erhöht Zufriedenheit",
        "category": "public"
    },

    # ===== MILITÄR =====
    "barracks": {
        "name": "Kaserne",
        "cost": {"coins": 120, "wood": 40, "stone": 50},
        "size": (2, 2),
        "color": color.rgb(140, 100, 90),
        "workers": 3,
        "military": True,
        "description": "Trainiert Soldaten",
        "category": "military"
    },
    "watchtower": {
        "name": "Wachturm",
        "cost": {"coins": 80, "wood": 30, "stone": 40},
        "size": (1, 1),
        "color": color.rgb(120, 110, 100),
        "workers": 2,
        "defense": 10,
        "radius": 10,
        "description": "Schützt die Umgebung",
        "category": "military"
    }
}

# ===== START-RESSOURCEN =====
STARTING_RESOURCES = {
    # Währung
    "coins": 150,

    # Rohstoffe
    "wood": 30,
    "stone": 15,
    "planks": 10,
    "iron_ore": 0,
    "iron_bar": 0,

    # Nahrung
    "water": 5,
    "wheat": 0,
    "flour": 0,
    "bread": 5,
    "fish": 0,
    "smoked_fish": 0,
    "meat": 0,
    "sausage": 0,

    # Textilien
    "wool": 0,
    "cloth": 0,
    "clothes": 0,

    # Werkzeuge & Waffen
    "tools": 0,
    "weapons": 0,

    # Luxus
    "beer": 0,

    # Bevölkerung
    "population": 0,
    "max_population": 0,
    "workers": 0,
    "available_workers": 0,
    "happiness": 100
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

# ===== BEWOHNER-BEDÜRFNISSE =====
# Verschiedene Bevölkerungsstufen und ihre Bedürfnisse
POPULATION_TIERS = {
    "settler": {
        "name": "Siedler",
        "happiness_threshold": 0,  # Ab 0 Punkte
        "needs": {
            "water": {"amount": 1, "interval": 30},  # 1 Wasser alle 30 Sekunden pro Person
            "bread": {"amount": 1, "interval": 45}
        },
        "tax_rate": 1,  # Münzen pro Minute pro Person
        "description": "Einfache Siedler mit Grundbedürfnissen"
    },
    "citizen": {
        "name": "Bürger",
        "happiness_threshold": 60,  # Ab 60 Glück
        "needs": {
            "water": {"amount": 1, "interval": 30},
            "bread": {"amount": 1, "interval": 40},
            "fish": {"amount": 1, "interval": 60},
            "clothes": {"amount": 1, "interval": 120}
        },
        "tax_rate": 3,
        "description": "Wohlhabendere Bürger mit mehr Bedürfnissen"
    },
    "patrician": {
        "name": "Patrizier",
        "happiness_threshold": 80,  # Ab 80 Glück
        "needs": {
            "water": {"amount": 1, "interval": 25},
            "bread": {"amount": 1, "interval": 35},
            "smoked_fish": {"amount": 1, "interval": 50},
            "sausage": {"amount": 1, "interval": 60},
            "clothes": {"amount": 1, "interval": 90},
            "beer": {"amount": 1, "interval": 100}
        },
        "tax_rate": 10,
        "description": "Reiche Patrizier mit hohen Ansprüchen"
    }
}

# Zufriedenheits-Modifikatoren
HAPPINESS_MODIFIERS = {
    "need_fulfilled": 2,  # +2 Glück wenn Bedürfnis erfüllt
    "need_missing": -5,   # -5 Glück wenn Bedürfnis fehlt
    "unemployed": -3,     # -3 Glück wenn arbeitslos
    "crowded": -10,       # -10 Glück wenn übervölkert
    "market_bonus": 15,   # +15 Glück in Reichweite von Markt
    "tavern_bonus": 20,   # +20 Glück in Reichweite von Taverne
    "fountain_bonus": 10, # +10 Glück in Reichweite von Brunnen
    "decay_rate": 0.1     # Glück sinkt um 0.1 pro Sekunde wenn keine Bedürfnisse erfüllt
}

# ===== TUTORIAL-SCHRITTE =====
TUTORIAL_STEPS = [
    {
        "id": 0,
        "title": "Willkommen bei Village Valley!",
        "text": "Baue deine eigene Siedlung auf! Nutze WASD zum Bewegen der Kamera.",
        "condition": None,
        "highlight": None,
        "duration": 8.0
    },
    {
        "id": 1,
        "title": "Baue eine Hütte",
        "text": "Drücke B um das Baumenü zu öffnen und baue eine Hütte für deine ersten Bewohner.",
        "condition": "building_placed:house",
        "highlight": "house",
        "auto_complete": False
    },
    {
        "id": 2,
        "title": "Holzproduktion",
        "text": "Baue 2 Holzfäller um Holz zu produzieren. Du brauchst Holz für weitere Gebäude!",
        "condition": "building_count:lumberjack:2",
        "highlight": "lumberjack",
        "auto_complete": False
    },
    {
        "id": 3,
        "title": "Nahrungsversorgung",
        "text": "Baue einen Bauernhof und eine Bäckerei. Deine Bewohner brauchen Brot!",
        "condition": "buildings_exist:farm,bakery",
        "highlight": "farm",
        "auto_complete": False
    },
    {
        "id": 4,
        "title": "Wasserversorgung",
        "text": "Vergiss nicht die Brunnen! Wasser ist lebensnotwendig.",
        "condition": "building_placed:well",
        "highlight": "well",
        "auto_complete": False
    },
    {
        "id": 5,
        "title": "Du bist bereit!",
        "text": "Großartig! Jetzt kannst du deine Siedlung weiter ausbauen. Viel Erfolg!",
        "condition": "population:4",
        "highlight": None,
        "duration": 5.0,
        "auto_complete": True
    }
]

# ===== SOUND-KONFIGURATION =====
SOUNDS = {
    "building_placed": "sounds/place.wav",
    "building_upgraded": "sounds/upgrade.wav",
    "resource_collected": "sounds/collect.wav",
    "button_click": "sounds/click.wav",
    "error": "sounds/error.wav",
    "achievement": "sounds/achievement.wav",
    "ambient_music": "sounds/ambient.mp3"
}

# Sound aktiviert (kann vom Spieler geändert werden)
SOUND_ENABLED = True
MUSIC_ENABLED = True
SOUND_VOLUME = 0.7
MUSIC_VOLUME = 0.4

# ===== ACHIEVEMENTS =====
ACHIEVEMENTS = {
    "first_settlement": {
        "name": "Erste Siedlung",
        "description": "Erreiche 10 Bewohner",
        "condition": "population:10",
        "icon": "🏘️"
    },
    "bread_basket": {
        "name": "Brotkorb",
        "description": "Produziere 100 Brote",
        "condition": "produced:bread:100",
        "icon": "🍞"
    },
    "industrialist": {
        "name": "Industrieller",
        "description": "Baue 20 Produktionsgebäude",
        "condition": "building_count_category:production:20",
        "icon": "🏭"
    },
    "happy_citizens": {
        "name": "Glückliche Bürger",
        "description": "Halte 90% Zufriedenheit für 5 Minuten",
        "condition": "happiness:90:300",
        "icon": "😊"
    }
}

# ===== GEBÄUDE-UPGRADES =====
# Upgrade-Kosten und Boni für jedes Level
UPGRADE_DATA = {
    "level_2": {
        "cost_multiplier": 1.5,  # 1.5x die Baukosten
        "production_bonus": 0.5,  # +50% Produktion
        "speed_bonus": 0.25,      # -25% Produktionszeit (schneller)
        "scale_bonus": 1.15,      # 15% größer
        "description": "Verbessertes Gebäude - +50% Effizienz"
    },
    "level_3": {
        "cost_multiplier": 2.5,  # 2.5x die Baukosten
        "production_bonus": 1.0,  # +100% Produktion (doppelt)
        "speed_bonus": 0.4,       # -40% Produktionszeit
        "scale_bonus": 1.3,       # 30% größer
        "description": "Meister-Gebäude - +100% Effizienz, teilweise automatisiert"
    }
}

# Welche Gebäude können upgraded werden
UPGRADEABLE_BUILDINGS = [
    "lumberjack", "sawmill", "farm", "mill", "bakery",
    "fishing_hut", "smokehouse", "hunters_lodge", "butcher",
    "quarry", "mine", "smelter", "toolmaker", "blacksmith",
    "sheep_farm", "weaver", "tailor", "brewery", "warehouse"
]

# ===== SPEICHERN/LADEN =====
SAVE_FILE_PATH = "saves/"
MAX_SAVE_SLOTS = 5  # Erhöht von 3 auf 5
AUTOSAVE_SLOT = "autosave"

# ===== STATISTIKEN =====
STATISTICS_TRACKED = [
    "total_buildings_built",
    "total_buildings_upgraded",
    "total_resources_produced",
    "total_resources_consumed",
    "total_coins_earned",
    "total_coins_spent",
    "peak_population",
    "peak_happiness",
    "total_playtime",
    "buildings_by_type",
    "production_by_resource"
]
