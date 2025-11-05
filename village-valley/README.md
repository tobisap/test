# 🏘️ VILLAGE VALLEY - Prototype v0.1

Ein charmantes Aufbau-Strategiespiel mit minimalistischer 3D-Ästhetik!

## 📋 Übersicht

Village Valley ist ein entspannendes Aufbauspiel, in dem du deine eigene Siedlung von einer kleinen Ansiedlung zu einer florierenden Stadt ausbaust. Verwalte Ressourcen, baue Produktionsketten auf und halte deine Bewohner glücklich!

### ✨ Features (v0.1 - Prototype)

- **Grid-basiertes Bauen**: Platziere Gebäude strategisch auf einem Grid
- **Ressourcen-Management**: Sammle und verwalte Holz, Stein, Münzen und mehr
- **Produktionsketten**: Erste einfache Warenkette (Holz → Bretter)
- **5 Gebäudetypen**:
  - 🪓 **Holzfäller**: Produziert Holz
  - 🏭 **Sägewerk**: Verarbeitet Holz zu Brettern
  - 🏠 **Hütte**: Wohnraum für Bewohner
  - 🏛️ **Lagerhaus**: Lagert Ressourcen
  - 💧 **Brunnen**: Versorgt mit Wasser
- **Isometrische 3D-Kamera**: Putzig-minimalistische Low-Poly-Optik
- **Echtzeit-UI**: Ressourcenanzeige, Baumenü und Spielsteuerung

## 🎮 Steuerung

### Kamera
- **WASD**: Kamera bewegen
- **Mausrad**: Zoom in/out
- **Q/E**: Kamera rotieren (90° Schritte)

### Spielsteuerung
- **B**: Baumenü öffnen/schließen
- **Linke Maustaste**: Gebäude platzieren
- **ESC**: Baumodus abbrechen
- **SPACE**: Pause/Fortsetzen
- **1/2/3**: Spielgeschwindigkeit (1x, 2x, 3x)

## 🚀 Installation

### Voraussetzungen
- Python 3.8 oder höher
- pip (Python Package Manager)

### Schritt 1: Repository klonen oder herunterladen
```bash
# Falls du git verwendest:
git clone <repository-url>
cd village-valley

# Oder einfach den Ordner entpacken und hineinnavigieren
```

### Schritt 2: Dependencies installieren
```bash
pip install -r requirements.txt
```

Falls du Probleme mit der Installation hast, installiere die Pakete einzeln:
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

## 🏗️ Gebäude-Guide

### Kosten-Übersicht

| Gebäude | Kosten | Funktion |
|---------|--------|----------|
| Holzfäller | 10 Münzen | Produziert Holz (1 pro 3 Sek) |
| Sägewerk | 20 Münzen, 5 Holz | Verarbeitet Holz zu Brettern |
| Hütte | 15 Münzen, 8 Holz | +2 Bevölkerung |
| Lagerhaus | 30 Münzen, 10 Holz | Lagert 100 Ressourcen |
| Brunnen | 25 Münzen, 5 Stein | Produziert Wasser |

### Tipps für den Einstieg

1. **Baue zuerst Holzfäller**: Holz ist die wichtigste Grundressource
2. **Dann ein Sägewerk**: Bretter werden für fortgeschrittene Gebäude benötigt
3. **Baue Hütten**: Mehr Bewohner = mehr Arbeiter = mehr Produktion
4. **Platziere strategisch**: Halte Produktionsgebäude nah zusammen
5. **Beobachte die Ressourcen**: Die Anzeige oben links zeigt dir alle Ressourcen

## 📊 Spielkonzept

### Ressourcen-System
Das Spiel nutzt verschiedene Ressourcen:
- 💰 **Münzen**: Hauptwährung zum Bauen
- 🌲 **Holz**: Grundressource (aus Holzfäller)
- 🪵 **Bretter**: Verarbeitetes Holz (aus Sägewerk)
- 🪨 **Stein**: Für spezielle Gebäude
- 💧 **Wasser**: Für Bewohner
- 👥 **Bevölkerung**: Bewohner deiner Stadt

### Produktionskette (v0.1)
```
Holzfäller → Holz → Sägewerk → Bretter
```

In späteren Versionen kommen komplexere Ketten hinzu!

## 🐛 Bekannte Einschränkungen (v0.1)

Dies ist ein früher Prototyp! Folgendes ist noch **nicht** implementiert:
- ❌ Bewohner-Bedürfnisse (Zufriedenheit)
- ❌ Militär-System
- ❌ Komplexe Warenketten
- ❌ Speichern/Laden
- ❌ Musik und Soundeffekte
- ❌ Tutorial
- ❌ Gebäude-Upgrades
- ❌ Verschiedene Biome

Diese Features kommen in zukünftigen Versionen!

## 🔧 Technische Details

### Projekt-Struktur
```
village-valley/
├── main.py                 # Haupteinstiegspunkt
├── requirements.txt        # Python-Dependencies
├── game/
│   ├── __init__.py
│   ├── config.py          # Spiel-Konfiguration
│   ├── resource_manager.py # Ressourcen-Verwaltung
│   ├── grid.py            # Grid-System
│   ├── building.py        # Gebäude-Logik
│   └── ui.py              # Benutzeroberfläche
└── README.md              # Diese Datei
```

### Verwendete Technologien
- **Python 3.8+**: Programmiersprache
- **Ursina Engine**: 3D-Game-Engine (basiert auf Panda3D)
- **Panda3D**: 3D-Rendering-Engine

### System-Anforderungen
- **Minimum**:
  - OS: Windows 10 / macOS 10.14 / Linux
  - RAM: 2 GB
  - Python: 3.8+
  - Grafik: Integrierte Grafikkarte

## 🎯 Roadmap

### Version 0.2 (geplant)
- ✅ Bewohner-System mit Bedürfnissen
- ✅ Speichern/Laden
- ✅ Mehr Gebäude (10+ Typen)
- ✅ Sound-Effekte

### Version 0.3 (geplant)
- ✅ Militär-System (Basis)
- ✅ Erweiterte Warenketten
- ✅ Tutorial
- ✅ Kampagnen-Modus

### Version 1.0 (Full Release)
- ✅ Alle Features aus dem Design-Dokument
- ✅ Musik
- ✅ Achievements
- ✅ Multiple Biome

## 🤝 Feedback & Contribution

Dies ist ein Prototyp! Feedback ist willkommen:
- Fehler gefunden? Bitte melden!
- Ideen für Features? Gerne teilen!
- Code-Verbesserungen? Pull Requests willkommen!

## 📝 Lizenz

[Bitte Lizenz hinzufügen]

## 🙏 Credits

**Game Design & Development**: [Dein Name]
**Engine**: Ursina Engine (pokepetter)
**Inspiration**: Monument Valley, Dorfromantik, Townscaper

---

**Viel Spaß beim Bauen deiner Siedlung!** 🏘️✨

*Version 0.1 - Prototype - 2025*
