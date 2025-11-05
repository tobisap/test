# 🏘️ VILLAGE VALLEY - v0.2

Ein charmantes Aufbau-Strategiespiel mit minimalistischer 3D-Ästhetik!

## 📋 Übersicht

Village Valley ist ein entspannendes Aufbauspiel, in dem du deine eigene Siedlung von einer kleinen Ansiedlung zu einer florierenden Stadt ausbaust. Verwalte Ressourcen, baue komplexe Produktionsketten auf, halte deine Bewohner glücklich und beobachte wie deine Siedlung wächst!

### ✨ Features (v0.2)

#### 🏗️ Erweiterte Gebäude-System
- **27+ Gebäudetypen** in 8 Kategorien:
  - 🏠 **Wohnen**: Hütte, Holzhaus, Steinhaus
  - 🌾 **Nahrung**: Bauernhof, Mühle, Bäckerei, Fischhütte, Räucherei, Jäger, Metzger
  - ⛏️ **Rohstoffe**: Holzfäller, Steinbruch, Mine, Schmelze, Sägewerk
  - 🛠️ **Handwerk**: Werkzeugmacher, Schmied
  - 🧵 **Textilien**: Schaffarm, Weberei, Schneiderei
  - 🍺 **Luxus**: Brauerei
  - 🏛️ **Öffentlich**: Marktplatz, Taverne, Springbrunnen, Lagerhaus, Brunnen
  - ⚔️ **Militär**: Kaserne, Wachturm

#### ⛓️ Komplexe Produktionsketten
- **Nahrung**: Weizen → Mehl → Brot
- **Nahrung**: Fisch → Geräucherter Fisch
- **Nahrung**: Fleisch → Würste
- **Textilien**: Wolle → Stoff → Kleidung
- **Rohstoffe**: Eisenerz → Eisenbarren → Werkzeuge/Waffen
- **Luxus**: Weizen + Wasser → Bier

#### 👥 Bewohner-System mit Bedürfnissen
- **3 Bevölkerungsstufen**:
  - **Siedler** (Starter): Brauchen Wasser & Brot
  - **Bürger** (ab 60% Glück): Brauchen zusätzlich Fisch & Kleidung
  - **Patrizier** (ab 80% Glück): Luxusbedürfnisse wie Würste, geräucherten Fisch & Bier

- **Dynamisches Zufriedenheitssystem**:
  - Bedürfnisse erfüllen = +Glück
  - Bedürfnisse fehlen = -Glück
  - Öffentliche Gebäude geben Boni
  - Unglückliche Bewohner wandern aus!

#### 💾 Speichern & Laden
- **F5**: Manuelles Speichern
- **F9**: Laden
- **Autosave** alle 5 Minuten
- Speichert kompletten Spielzustand (Gebäude, Ressourcen, Bevölkerung)

#### 🎓 Interaktives Tutorial
- 6 Tutorial-Schritte für neue Spieler
- Führt durch Grundmechaniken
- Überspringbar mit **T**-Taste

#### 🎨 Verbessertes UI
- **Kategorien im Baumenü** (Nahrung, Rohstoffe, Handwerk, etc.)
- **Zufriedenheits-Anzeige** mit Farbcodierung (Grün/Gelb/Rot)
- **Tutorial-Panel** mit Fortschrittsanzeige
- **Speichern/Laden-Menü**
- Bessere Ressourcen-Übersicht mit Icons (💰🌲🪨🍞💧👥)

#### 🔊 Sound-System
- Sound-Manager mit Event-basierter Architektur
- Unterstützung für Musik und Sound-Effekte
- (Sounds selbst müssen noch hinzugefügt werden)

## 🎮 Steuerung

### Kamera
- **WASD**: Kamera bewegen
- **Mausrad**: Zoom in/out
- **Q/E**: Kamera rotieren (90° Schritte)

### Spielsteuerung
- **B**: Baumenü öffnen/schließen
- **Linke Maustaste**: Gebäude platzieren
- **ESC**: Baumodus/Menüs abbrechen
- **SPACE**: Pause/Fortsetzen
- **1/2/3**: Spielgeschwindigkeit (1x, 2x, 3x)
- **F5**: Spiel speichern
- **F9**: Spiel laden
- **T**: Tutorial überspringen

## 🚀 Installation

### Voraussetzungen
- Python 3.8 oder höher
- pip (Python Package Manager)

### Schritt 1: Repository klonen oder herunterladen
```bash
cd village-valley
```

### Schritt 2: Dependencies installieren
```bash
pip install -r requirements.txt
```

Falls Probleme auftreten:
```bash
pip install ursina
```

### Schritt 3: Spiel starten
```bash
python main.py
```

Oder unter Linux/Mac:
```bash
python3 main.py
```

## 🏗️ Spielanleitung

### Erste Schritte

1. **Starte das Tutorial**: Beim ersten Start führt dich ein Tutorial durch die Grundlagen

2. **Baue Wohnhäuser**: Drücke **B**, wähle "Wohnen" → "Hütte"
   - Jede Hütte bringt +2 Bewohner
   - Bewohner generieren Steuereinnahmen

3. **Nahrungsproduktion aufbauen**:
   - **Bauernhof**: Produziert Weizen
   - **Mühle**: Verarbeitet Weizen zu Mehl
   - **Bäckerei**: Backt Brot aus Mehl
   - **Brunnen**: Versorgt mit Wasser

4. **Ressourcen sichern**:
   - **Holzfäller**: Für Holz
   - **Steinbruch**: Für Stein
   - **Sägewerk**: Verarbeitet Holz zu Brettern

5. **Bewohner glücklich halten**:
   - Erfülle ihre Bedürfnisse (siehe Status oben links)
   - Baue öffentliche Gebäude (Marktplatz, Taverne, Springbrunnen)
   - Halte die Zufriedenheit über 50%

### Produktionsketten-Übersicht

#### Nahrung 🌾
```
Bauernhof → Weizen → Mühle → Mehl → Bäckerei → Brot
Fischhütte → Fisch → Räucherei → Geräucherter Fisch
Jäger → Fleisch → Metzger → Würste
Brunnen → Wasser
```

#### Rohstoffe & Handwerk ⚒️
```
Holzfäller → Holz → Sägewerk → Bretter
Steinbruch → Stein
Mine → Eisenerz → Schmelze → Eisenbarren → Schmied → Waffen
Holz + Eisenbarren → Werkzeugmacher → Werkzeuge
```

#### Textilien 🧵
```
Schaffarm → Wolle → Weberei → Stoff → Schneiderei → Kleidung
```

#### Luxus 🍺
```
Bauernhof (Weizen) + Wasser → Brauerei → Bier
```

### Bewohner-Bedürfnisse

| Stufe | Ab Glück | Bedürfnisse | Steuern |
|-------|----------|-------------|---------|
| **Siedler** | 0% | Wasser, Brot | 1 💰/Min |
| **Bürger** | 60% | + Fisch, Kleidung | 3 💰/Min |
| **Patrizier** | 80% | + Würste, Bier, Ger. Fisch | 10 💰/Min |

### Tipps für fortgeschrittene Spieler

1. **Produktionsketten optimieren**: Platziere zusammengehörige Gebäude nah beieinander

2. **Mehrfachproduktion**: Baue mehrere Gebäude des gleichen Typs für höheren Output

3. **Öffentliche Gebäude strategisch platzieren**:
   - Marktplatz (+15% Glück in Reichweite 8)
   - Taverne (+20% Glück in Reichweite 6, verbraucht Bier!)
   - Springbrunnen (+10% Glück in Reichweite 5)

4. **Ressourcen-Überschuss**: Achte auf die Produktionsraten (z.B. "+5/min")

5. **Regelmäßig speichern**: Nutze F5 oder warte auf den Autosave

## 📊 Gebäude-Kosten-Tabelle (Auswahl)

| Gebäude | Kosten | Produktion | Arbeiter |
|---------|--------|------------|----------|
| Hütte | 15💰 8🌲 | +2👥 | 0 |
| Holzfäller | 10💰 | 1🌲/3s | 1 |
| Bauernhof | 25💰 10🌲 | 2🌾/8s | 2 |
| Bäckerei | 50💰 20🌲 5🪨 | 3🍞/5s | 2 |
| Marktplatz | 100💰 40🌲 30🪨 | +15% Glück | 2 |
| Mine | 80💰 30🌲 20🪨 | 1⛏️/10s | 3 |

Vollständige Liste: Drücke **B** im Spiel und wechsle durch die Kategorien!

## 🎯 Was ist neu in v0.2?

### Gegenüber v0.1:

✅ **+22 neue Gebäude** (von 5 auf 27)
✅ **Bewohner-System** mit Bedürfnissen und 3 Stufen
✅ **Zufriedenheitssystem** (Glück beeinflusst Bevölkerung)
✅ **6 komplexe Produktionsketten** (Nahrung, Textilien, etc.)
✅ **Speichern/Laden** (F5/F9 + Autosave)
✅ **Interaktives Tutorial** (6 Schritte)
✅ **Kategorisiertes Baumenü** (8 Kategorien)
✅ **Sound-System-Architektur**
✅ **Verbesserte UI** mit Icons und Farbcodierung
✅ **Öffentliche Gebäude** mit Glücks-Boni
✅ **Steuer-Einkommen** von Bewohnern

## 🔧 Technische Details

### Projekt-Struktur
```
village-valley/
├── main.py                    # Hauptspiel & Game-Loop
├── requirements.txt           # Python-Dependencies
├── saves/                     # Spielstände (auto-generiert)
├── game/
│   ├── __init__.py
│   ├── config.py             # Konfiguration (27 Gebäude, Bedürfnisse, etc.)
│   ├── resource_manager.py  # Ressourcen-Verwaltung
│   ├── grid.py               # Grid-basiertes Bau-System
│   ├── building.py           # Gebäude-Logik & Produktion
│   ├── ui.py                 # UI (HUD, Menüs, Tutorial-Panel)
│   ├── population.py         # Bewohner-System (NEU!)
│   ├── tutorial.py           # Tutorial-Manager (NEU!)
│   ├── sound_manager.py      # Sound-System (NEU!)
│   └── save_system.py        # Speichern/Laden (NEU!)
└── README.md                  # Diese Datei
```

### Verwendete Technologien
- **Python 3.8+**: Programmiersprache
- **Ursina Engine**: 3D-Game-Engine (basiert auf Panda3D)
- **JSON**: Speicherstand-Format

### System-Anforderungen
- **OS**: Windows 10 / macOS 10.14 / Linux
- **RAM**: 4 GB empfohlen
- **Python**: 3.8+
- **Grafik**: Integrierte Grafikkarte ausreichend

## 🐛 Bekannte Einschränkungen

Dies ist Version 0.2! Folgendes ist noch **nicht** oder **teilweise** implementiert:

- ❌ Komplette Militär-Mechaniken (Angriffe, Verteidigung)
- ❌ Echte Sound-Effekte und Musik (Struktur vorhanden)
- ❌ Achievements-System (geplant)
- ❌ Verschiedene Biome
- ❌ Jahreszeiten
- ❌ Gebäude-Upgrades (Level 2/3)
- ❌ Handel mit NPCs
- ❌ Kampagnen-Modus
- ⚠️ Tutorial könnte erweitert werden
- ⚠️ Baumenü-Scrolling (max. 6 Gebäude pro Kategorie sichtbar)

Diese Features kommen in zukünftigen Versionen!

## 🎯 Roadmap

### Version 0.3 (geplant)
- ✅ Gebäude-Upgrades (Stufe 2 & 3)
- ✅ Echte Sound-Effekte
- ✅ Achievements-System
- ✅ Erweiterte Warenketten
- ✅ Mehrere Speicherslots
- ✅ Statistiken-Bildschirm

### Version 0.4 (geplant)
- ✅ Militär-System mit Angriffen
- ✅ Kampagnen-Modus (5 Szenarien)
- ✅ Verschiedene Biome
- ✅ Jahreszeiten-System
- ✅ Handel mit NPCs

### Version 1.0 (Full Release)
- ✅ Alle Features aus dem Design-Dokument
- ✅ Hintergrundmusik
- ✅ Komplett balanciertes Gameplay
- ✅ Polish & Bug-Fixes

## 🤝 Feedback & Contribution

Feedback ist herzlich willkommen!

- 🐛 Bugs gefunden? Bitte melden!
- 💡 Ideen für Features? Gerne teilen!
- 💻 Code-Verbesserungen? Pull Requests willkommen!

## 📝 Change-Log

### v0.2 (aktuell)
- Hinzugefügt: 22 neue Gebäudetypen
- Hinzugefügt: Bewohner-System mit Bedürfnissen
- Hinzugefügt: Zufriedenheitssystem
- Hinzugefügt: Komplexe Produktionsketten
- Hinzugefügt: Speichern/Laden-System
- Hinzugefügt: Interaktives Tutorial
- Hinzugefügt: Sound-System-Architektur
- Verbessert: UI mit Kategorien und Icons
- Verbessert: Ressourcen-Management
- ~2500 Zeilen Code hinzugefügt

### v0.1 (Initial Prototype)
- Basis-Gameplay mit 5 Gebäuden
- Grid-basiertes Bauen
- Einfache Produktionskette (Holz → Bretter)
- Kamera-System
- Grundlegendes UI

## 🙏 Credits

**Game Design & Development**: [Dein Name]
**Engine**: Ursina Engine (pokepetter)
**Inspiration**: Monument Valley, Dorfromantik, Townscaper

---

**Viel Spaß beim Aufbau deiner blühenden Siedlung!** 🏘️✨

*Version 0.2 - Major Update - November 2025*
