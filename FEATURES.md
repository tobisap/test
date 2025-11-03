# GymConnect - Feature-Übersicht

Detaillierte Beschreibung aller Features der GymConnect App.

## 📱 Screens

### 1. Login/Register Screen

**Funktionen:**
- Email & Passwort Authentifizierung
- Registrierung neuer Nutzer
- Passwort-Eingabe mit Sichtbarkeits-Toggle
- Wechsel zwischen Login und Registrierung
- Feature-Highlights am unteren Bildschirmrand
- Error-Handling mit Snackbar

**Mock-Daten:**
- Aktuell simulierte Authentifizierung
- Daten werden lokal in AsyncStorage gespeichert
- Für Production: Backend-API Integration erforderlich

---

### 2. Home Screen

**Hauptbereiche:**

#### Header
- Personalisierte Begrüßung mit Nutzernamen
- Avatar-Anzeige
- Aktuelles Fitnessstudio

#### Motivations-Bereich
- Zufällige motivierende Sprüche
- Wechselt bei jedem App-Start
- 5 verschiedene motivierende Zitate

#### Streak-Tracker
- Feuer-Icon für aktuelle Streak
- Anzahl der aufeinanderfolgenden Trainingstage
- Fortschrittsbalken (Ziel: 30 Tage)
- Motivierende Texte

#### Statistik-Übersicht
- **Workouts**: Gesamtanzahl absolvierter Workouts
- **kg bewegt**: Gesamtgewicht über alle Workouts
- **Badges**: Anzahl freigeschalteter Achievements
- Visuell ansprechende Icons pro Statistik

#### Quick Actions
- **Workout starten**: Direkter Start eines neuen Workouts
- **Gym-Mates**: Finde Trainingskollegen (Coming Soon)
- **Spotting**: Bitte um Hilfe beim Training (Coming Soon)

#### Neueste Erfolge
- Horizontales Scrolling durch Badge-Sammlung
- Badge-Rarity-Anzeige (Common, Rare, Epic, Legendary)
- Badge-Icons mit Farb-Coding

#### Tages-Challenge
- Tägliche Herausforderung
- Fortschrittsanzeige in %
- Beispiel: "Absolviere ein 30-minütiges Training"

---

### 3. Workout Screen

**Workout-Flow:**

#### Idle State (Kein aktives Workout)
- Großes Dumbbell-Icon
- "Workout starten" Button
- Workout-Tipps für Neulinge

#### Aktives Workout
- Workout-Header mit Feuer-Icon
- Liste aller hinzugefügten Übungen
- Abbrechen-Button (oben rechts)

#### Übung hinzufügen
- Modal mit Kategorien-Auswahl
  - Chest (Brust)
  - Back (Rücken)
  - Legs (Beine)
  - Shoulders (Schultern)
  - Arms (Arme)
  - Core (Rumpf)
  - Cardio
- Vordefinierte Übungen pro Kategorie
- Möglichkeit, eigene Übungen einzugeben
- Satz-Management:
  - Gewicht (kg)
  - Wiederholungen
  - Sätze können hinzugefügt werden
  - Checkboxen für abgeschlossene Sätze

#### Workout abschließen
- Automatische Berechnung:
  - Gesamtgewicht (Summe aller Sets × Wiederholungen × Gewicht)
  - Gesamtzeit
  - Anzahl Übungen
- Speicherung in Workout-Historie
- Update der User-Statistiken

**Features:**
- Echtzeit-Tracking während des Workouts
- Set-by-Set Completion
- Kategorie-basierte Organisation
- Visuelles Feedback für abgeschlossene Sets

---

### 4. Leaderboard Screen

**Filter-Optionen:**

#### Leaderboard-Typ
- **Studio**: Nur Nutzer aus dem eigenen Fitnessstudio
- **Lokal**: Nutzer aus der Region/Stadt
- **Global**: Alle App-Nutzer weltweit

#### Zeitraum
- **Heute**: Beste Leistungen des heutigen Tages
- **Woche**: Beste Leistungen der aktuellen Woche
- **Monat**: Beste Leistungen des aktuellen Monats
- **Gesamt**: All-Time Bestleistungen

#### Kategorie
- Filter nach Trainings-Kategorie (Chest, Back, Legs, etc.)
- Spezifische Übungen innerhalb der Kategorien

**Visualisierung:**

#### Top 3 Podium
- Grafische Darstellung der Top 3
- Gold (1.), Silber (2.), Bronze (3.)
- Größere Avatare und Hervorhebung
- Trophy-Icons mit Farb-Coding
- Platzierungs-Höhen unterschiedlich (1. höchster Podest)

#### Vollständige Rangliste
- Scrollbare Liste ab Platz 4
- Jeder Eintrag zeigt:
  - Rang mit farbigem Badge
  - Avatar
  - Nutzername
  - Übungsname
  - Score (Gewicht in kg)
  - Rang-Veränderung (↑↓)
- Hervorhebung des eigenen Profils (Orange Border)
- "Du"-Badge für eigenes Profil

**Features:**
- Echtzeit-Updates (bei Backend-Integration)
- Rang-Veränderungen visualisiert
- Motivierende Wettbewerbs-Atmosphäre
- Fairness durch Kategorien und Zeiträume

---

### 5. Feed Screen

**Post-Typen:**

1. **Workout Post**
   - Teilen absolvierter Workouts
   - Übungsdetails
   - Dauer und Gewicht
   - Icon: Dumbbell

2. **Personal Best (PB)**
   - Neue persönliche Rekorde
   - Vorheriger Rekord vs. Neuer Rekord
   - Icon: Trending-Up
   - Farbe: Grün

3. **Badge Post**
   - Freigeschaltete Achievements
   - Badge-Anzeige mit Rarity
   - Icon: Trophy
   - Farbe: Gold

4. **Achievement**
   - Spezielle Erfolge
   - Meilensteine
   - Icon: Star
   - Farbe: Lila

5. **Motivation**
   - Motivierende Posts
   - Durchhalteparolen
   - Icon: Fire
   - Farbe: Rot

**Interaktionen:**

- **Likes**: Herz-Icon, zählt Anzahl Likes
- **Comments**: Kommentar-Icon, zeigt Anzahl Kommentare
- **Share**: Teilen-Funktion
- **Comment-Anzeige**: Kommentare direkt unter Post sichtbar

**Filter:**
- Alle Posts
- Nur Workouts
- Nur Rekorde
- Nur Badges
- Nur Freunde

**Features:**
- Pull-to-Refresh
- Infinite Scroll (bei Backend-Integration)
- Echtzeit-Updates
- Rich Media (Text, Badges, Bilder)

---

### 6. Profile Screen

**Profil-Header:**
- Großer Avatar (100px)
- Nutzername
- Username (@handle)
- Aktuelles Fitnessstudio
- Streak-Badge mit Feuer-Icon

**Statistik-Grid:**
- 2×2 Grid mit Stats:
  1. Workouts (Anzahl)
  2. kg bewegt (Gesamtgewicht)
  3. Badges (Anzahl)
  4. Rang (Position in Leaderboard)

**Badge-Sammlung:**
- 4 Spalten Grid
- Badges mit Rarity-Farben
- Kleine Rarity-Dots unter jedem Badge
- Badge-Namen unter Icons
- Scrollbar bei vielen Badges

**Persönliche Bestleistungen:**
- Liste der Top-PBs
- Übungsname mit Icon
- Beste Leistung (Gewicht/Zeit)
- Kategorie-basierte Icons

**Einstellungen:**
- **Profil bearbeiten**: Avatar, Name, Bio ändern
- **Studio ändern**: Fitnessstudio wechseln
- **Push-Notifications**: Toggle für Benachrichtigungen
- **Premium Upgrade**: Link zu Premium-Features

**Logout:**
- Logout-Button (rot umrandet)
- Bestätigungs-Dialog
- Sichere Abmeldung

---

## 🎨 Design-System

### Farben

**Primary Palette:**
```
Primary:   #FF6B35 (Orange) - Call-to-Actions, Highlights
Secondary: #4CAF50 (Grün)   - Success, Positive Actions
Tertiary:  #2196F3 (Blau)   - Info, Links
```

**Background:**
```
Background: #121212 (Dunkel)
Surface:    #1e1e1e (Dunkelgrau)
Surface2:   #2a2a2a (Helleres Grau)
```

**Semantic Colors:**
```
Error:   #F44336 (Rot)
Warning: #FF9800 (Orange)
Success: #4CAF50 (Grün)
```

**Badge Rarity:**
```
Common:    #B0BEC5 (Silber)
Rare:      #42A5F5 (Blau)
Epic:      #AB47BC (Lila)
Legendary: #FFD700 (Gold)
```

### Icons

**Verwendete Icon-Sets:**
- MaterialCommunityIcons (von Expo Vector Icons)
- Konsistente Icon-Größen: 24px (Standard), 32px (Groß), 16px (Klein)

### Typography

**Varianten:**
- `headlineLarge`: 32px, Bold
- `headlineMedium`: 28px, Bold
- `titleLarge`: 22px, Semi-Bold
- `titleMedium`: 16px, Medium
- `bodyLarge`: 16px, Regular
- `bodyMedium`: 14px, Regular
- `bodySmall`: 12px, Regular

### Spacing

```
Small:  8px
Medium: 16px
Large:  24px
XLarge: 32px
```

---

## 🔔 Notifications (Geplant)

### Push-Benachrichtigungen

**Typen:**
1. **Workout Reminder**: "Zeit fürs Training! 💪"
2. **Freundschaftsanfrage**: "Max möchte dein Gym-Mate werden"
3. **Spotting Request**: "Lisa braucht Hilfe beim Bankdrücken"
4. **Neues Badge**: "Du hast ein neues Badge freigeschaltet! 🏆"
5. **Leaderboard Update**: "Du wurdest auf Platz 3 überholt!"
6. **Challenge Einladung**: "Tom fordert dich heraus!"
7. **Kommentar**: "Sarah hat deinen Post kommentiert"
8. **Like**: "Dein Post hat 10 Likes erreicht!"

**Timing:**
- Tägliche Motivation: 8:00 Uhr
- Reminder: Basierend auf üblichem Training-Zeitpunkt
- Echtzeit: Social Interactions (Likes, Comments)

---

## 🎮 Gamification

### Badge-System

**Streak Badges:**
- 3-Tage-Streak (Common)
- 7-Tage-Streak (Rare)
- 14-Tage-Streak (Epic)
- 30-Tage-Streak (Legendary)

**Workout Badges:**
- Erste Schritte (Common) - Erstes Workout
- Training-Enthusiast (Rare) - 10 Workouts
- Fitness-Veteran (Epic) - 50 Workouts
- Gym-Legende (Legendary) - 100 Workouts

**Gewichts-Badges:**
- Kraftanfänger (Common) - 10.000kg gesamt bewegt
- Starker Athlet (Rare) - 50.000kg gesamt bewegt
- Kraftprotz (Epic) - 100.000kg gesamt bewegt
- Kraftmonster (Legendary) - 500.000kg gesamt bewegt

**Spezifische Übungs-Badges:**
- 50kg Club (Common) - 50kg bei Hauptübung
- 100kg Club (Rare) - 100kg bei Hauptübung
- 150kg Club (Epic) - 150kg bei Hauptübung
- 200kg Club (Legendary) - 200kg bei Hauptübung

**Cardio Badges:**
- Lauf-Starter (Common) - 10km gesamt
- Marathon-Vorbereiter (Rare) - 50km gesamt
- Ausdauer-Champion (Epic) - 100km gesamt
- Ultra-Runner (Legendary) - 500km gesamt

**Social Badges:**
- Networker (Common) - 5 Gym-Mates
- Community-Member (Rare) - 20 Gym-Mates
- Social-Butterfly (Epic) - 50 Gym-Mates
- Gym-Influencer (Legendary) - 100 Gym-Mates

### Level-System (Geplant)

- XP basierend auf Workouts, Badges, Social Interactions
- Level 1-100
- Spezielle Belohnungen pro Level

---

## 💎 Premium Features (GymConnect Pro)

**Erweiterte Statistiken:**
- Detaillierte Fortschritts-Graphen
- Muskelgruppen-Analyse
- Volumen-Tracking über Zeit
- 1RM-Rechner
- Vergleich mit Vormonaten

**Training:**
- KI-generierte Trainingspläne
- Video-Tutorials für Übungen
- Form-Check durch KI (Video-Upload)
- Personalisierte Workout-Vorschläge

**Social:**
- Exklusive Badges
- Custom Avatare
- Premium-Profilrahmen
- Private Challenges erstellen

**App:**
- Keine Werbung
- Offline-Modus
- Export zu CSV/PDF
- Cloud-Backup

**Preis:**
- 4,99€/Monat
- 49,99€/Jahr (2 Monate gratis)

---

## 🔮 Zukünftige Features

### Phase 1 (Q1 2025)
- [ ] Backend-Integration (Firebase/Supabase)
- [ ] Push-Notifications
- [ ] Gym-Mates System
- [ ] Spotting-Request

### Phase 2 (Q2 2025)
- [ ] Video-Upload für Übungen
- [ ] KI-basierte Workout-Vorschläge
- [ ] Private Messages
- [ ] Group Challenges

### Phase 3 (Q3 2025)
- [ ] Live-Tracking während Workout
- [ ] Integration mit Apple Health / Google Fit
- [ ] Trainer-Profil-Accounts
- [ ] Bezahlte Trainingspläne

### Phase 4 (Q4 2025)
- [ ] AR-Features (Form-Check)
- [ ] Virtual Competitions
- [ ] Brand Partnerships
- [ ] Merchandise Shop

---

**Viel Erfolg mit GymConnect!** 🚀💪
