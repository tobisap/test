# GymConnect - Fitness Community App

Eine interaktive Mobile App (iOS & Android), die die Motivation und den Community-Gedanken im Fitnessstudio fördert. Nutzer können ihre Trainingserfolge teilen, sich in Bestenlisten messen und sich täglich gegenseitig zu neuen Höchstleistungen anspornen.

## Features

### 🏆 Highscore & Gamification (Motivation)

- **Bestenlisten**: Lokale und globale Leaderboards für spezifische Übungen
- **Power-Ups/Badges**: Virtuelle Auszeichnungen für erreichte Meilensteine
- **Progress-Tracking**: Visuelle Darstellung des eigenen Fortschritts und der persönlichen Bestleistungen
- **Jubel-Animationen**: Feier bei neuen Highscores

### 🤝 Social Connection (Community)

- **Gym-Mates Feature**: Finde Trainingskollegen im selben Fitnessstudio
- **Spotting-Request**: Bitte andere Nutzer in Echtzeit um Hilfe beim Spotten
- **Aktivitätsfeed**: Teile Workouts, neue PBs und motivierende Posts
- **Group Challenges**: Private Gruppen für selbst erstellte Challenges

### 🔥 Tägliche Motivation (Dranbleiben)

- **Täglicher Motivations-Push**: Personalisierte Push-Benachrichtigungen
- **Workout-Vorschläge**: KI-basierte "Power-Workouts" basierend auf Zielen
- **Streak Visualisierung**: Belohnung für tägliches/wöchentliches Training

## Tech Stack

- **Framework**: React Native mit Expo
- **Language**: TypeScript
- **UI Library**: React Native Paper (Material Design 3)
- **Navigation**: React Navigation
- **State Management**: React Context API
- **Local Storage**: AsyncStorage
- **Notifications**: Expo Notifications

## Projektstruktur

```
/src
  /contexts         # Context Provider (Auth, Workout)
    - AuthContext.tsx
    - WorkoutContext.tsx
  /navigation       # Navigation Setup
    - AppNavigator.tsx
  /screens          # App Screens
    - LoginScreen.tsx
    - HomeScreen.tsx
    - WorkoutScreen.tsx
    - LeaderboardScreen.tsx
    - FeedScreen.tsx
    - ProfileScreen.tsx
  /types            # TypeScript Type Definitions
    - index.ts
```

## Installation

### Voraussetzungen

- Node.js (v18 oder höher)
- npm oder yarn
- Expo CLI
- Expo Go App (für Testing auf dem Handy)

### Setup

1. **Repository klonen oder herunterladen**
   ```bash
   cd /path/to/project
   ```

2. **Dependencies installieren**
   ```bash
   npm install
   ```

3. **App starten**
   ```bash
   npm start
   ```

4. **App auf dem Gerät testen**
   - iOS: Drücke `i` im Terminal oder scanne den QR-Code mit der Expo Go App
   - Android: Drücke `a` im Terminal oder scanne den QR-Code mit der Expo Go App
   - Web: Drücke `w` im Terminal

## Verfügbare Scripts

- `npm start` - Startet den Expo Development Server
- `npm run android` - Startet die App auf einem Android Emulator/Gerät
- `npm run ios` - Startet die App auf einem iOS Simulator (nur macOS)
- `npm run web` - Startet die App im Browser

## Screens & Features

### 1. Login/Register Screen
- Email & Passwort Authentifizierung
- Registrierung neuer Nutzer
- Mock-Authentication (in Production: API-Integration)

### 2. Home Screen
- Personalisierte Begrüßung
- Motivationale Tages-Quotes
- Streak-Tracker mit Fortschrittsanzeige
- Statistik-Übersicht (Workouts, kg bewegt, Badges)
- Quick Actions (Workout starten, Gym-Mates, Spotting)
- Neueste Badges-Anzeige
- Tages-Challenge mit Fortschritt

### 3. Workout Screen
- Workout starten/beenden
- Übungen hinzufügen mit Kategorie-Auswahl
- Sätze und Wiederholungen tracken
- Set-by-Set Completion Tracking
- Workout-Historie
- Automatische Statistik-Berechnung

### 4. Leaderboard Screen
- Typ-Auswahl (Studio, Lokal, Global)
- Zeitraum-Filter (Heute, Woche, Monat, Gesamt)
- Kategorie-Filter (Chest, Back, Legs, etc.)
- Top 3 Podium-Anzeige
- Vollständige Rangliste
- Rang-Veränderungen (Auf-/Abstieg)
- Hervorhebung des eigenen Profils

### 5. Feed Screen
- Social Activity Feed
- Post-Typen (Workout, Personal Best, Badge, etc.)
- Like & Comment Funktionen
- Post-Filterung nach Typ
- Pull-to-Refresh
- Badge-Anzeigen in Posts

### 6. Profile Screen
- Nutzer-Profil mit Avatar
- Streak-Badge
- Statistik-Grid (Workouts, kg, Badges, Rang)
- Badge-Sammlung mit Seltenheits-Anzeige
- Persönliche Bestleistungen
- Einstellungen (Profil bearbeiten, Studio ändern, Notifications)
- Premium-Upgrade Option
- Logout-Funktion

## Theme & Design

### Farbschema
- **Primary**: `#FF6B35` (Orange)
- **Secondary**: `#4CAF50` (Grün)
- **Tertiary**: `#2196F3` (Blau)
- **Background**: `#121212` (Dark)
- **Surface**: `#1e1e1e` (Dark Gray)
- **Error**: `#F44336` (Rot)

### Badge Seltenheiten
- **Common**: `#B0BEC5` (Silber)
- **Rare**: `#42A5F5` (Blau)
- **Epic**: `#AB47BC` (Lila)
- **Legendary**: `#FFD700` (Gold)

## Datenmodell

### User
```typescript
{
  id: string;
  username: string;
  email: string;
  displayName: string;
  avatar?: string;
  gymId?: string;
  gymName?: string;
  streak: number;
  totalWorkouts: number;
  badges: Badge[];
}
```

### Workout
```typescript
{
  id: string;
  userId: string;
  exercises: Exercise[];
  duration: number;
  totalWeight: number;
  date: Date;
  isPublic: boolean;
  likes: string[];
  comments: Comment[];
}
```

### Exercise
```typescript
{
  id: string;
  name: string;
  category: ExerciseCategory;
  sets: Set[];
  personalBest?: boolean;
}
```

Siehe `src/types/index.ts` für vollständige Type-Definitionen.

## Zukünftige Features (Roadmap)

### Phase 1 - Backend Integration
- [ ] Firebase/Supabase Backend Setup
- [ ] Echtzeit-Datenbank Integration
- [ ] Cloud-basierte Authentifizierung
- [ ] Push-Notifications Implementation

### Phase 2 - Social Features
- [ ] Gym-Mates System
- [ ] Spotting-Request Feature
- [ ] Private Messages
- [ ] Friend Requests & Following System

### Phase 3 - Advanced Features
- [ ] KI-basierte Workout-Vorschläge
- [ ] Video-Upload für Übungen
- [ ] Live-Tracking während des Workouts
- [ ] Integration mit Fitness-Trackern (Apple Health, Google Fit)

### Phase 4 - Monetarisierung
- [ ] Premium Subscription (GymConnect Pro)
- [ ] Erweiterte Statistiken & Analysen
- [ ] Personalisierte Trainingspläne
- [ ] Werbefreie Nutzung
- [ ] Exklusive Badges & Avatare

## API Integration

Die App verwendet derzeit Mock-Daten. Für Production sollte eine Backend-API implementiert werden:

### Endpoints (Beispiel)
```
POST   /api/auth/login
POST   /api/auth/register
GET    /api/users/:id
PUT    /api/users/:id
POST   /api/workouts
GET    /api/workouts/:userId
GET    /api/leaderboard/:type/:period
GET    /api/feed
POST   /api/posts
POST   /api/posts/:id/like
POST   /api/posts/:id/comments
```

## Testing

Die App kann getestet werden mit:
- **Expo Go App** (iOS & Android)
- **iOS Simulator** (macOS erforderlich)
- **Android Emulator**
- **Web Browser**

## Deployment

### iOS (App Store)
```bash
expo build:ios
```

### Android (Google Play)
```bash
expo build:android
```

Siehe [Expo Dokumentation](https://docs.expo.dev/build/introduction/) für detaillierte Build-Anweisungen.

## Lizenz

Dieses Projekt ist für Entwicklungs- und Demonstrationszwecke erstellt.

## Support & Kontakt

Bei Fragen oder Problemen:
- Erstelle ein Issue im Repository
- Kontaktiere das Entwicklerteam

## Credits

- **UI Framework**: React Native Paper
- **Icons**: MaterialCommunityIcons (Expo Vector Icons)
- **Navigation**: React Navigation

---

**Viel Erfolg beim Training mit GymConnect!** 💪🏆
