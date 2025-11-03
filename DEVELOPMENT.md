# GymConnect - Development Guide

Dieser Guide enthält wichtige Informationen für Entwickler, die an der GymConnect App arbeiten.

## Quick Start

```bash
# Dependencies installieren
npm install

# Development Server starten
npm start

# Auf spezifischer Plattform starten
npm run android  # Android
npm run ios      # iOS (nur macOS)
npm run web      # Web Browser
```

## Entwicklungsumgebung Setup

### Erforderliche Tools

1. **Node.js** (v18+)
   ```bash
   node --version  # Sollte v18+ sein
   ```

2. **Expo CLI**
   ```bash
   npm install -g expo-cli
   ```

3. **Expo Go App** auf Smartphone
   - iOS: [App Store](https://apps.apple.com/app/expo-go/id982107779)
   - Android: [Google Play](https://play.google.com/store/apps/details?id=host.exp.exponent)

4. **Für iOS Development** (optional, nur macOS)
   - Xcode (neueste Version)
   - iOS Simulator

5. **Für Android Development** (optional)
   - Android Studio
   - Android Emulator

## Projektstruktur

```
gymconnect/
├── src/
│   ├── contexts/           # React Context Providers
│   │   ├── AuthContext.tsx
│   │   └── WorkoutContext.tsx
│   ├── navigation/         # Navigation Setup
│   │   └── AppNavigator.tsx
│   ├── screens/            # App Screens
│   │   ├── LoginScreen.tsx
│   │   ├── HomeScreen.tsx
│   │   ├── WorkoutScreen.tsx
│   │   ├── LeaderboardScreen.tsx
│   │   ├── FeedScreen.tsx
│   │   └── ProfileScreen.tsx
│   └── types/              # TypeScript Types
│       └── index.ts
├── assets/                 # Images, Fonts, etc.
├── App.tsx                 # Root Component
├── app.json                # Expo Configuration
└── package.json            # Dependencies
```

## Code Style Guidelines

### TypeScript

- Verwende **TypeScript** für alle neuen Dateien
- Definiere alle Types in `src/types/index.ts`
- Vermeide `any` - verwende spezifische Types

```typescript
// ✅ Gut
interface User {
  id: string;
  name: string;
}

// ❌ Schlecht
const user: any = {};
```

### React Components

- Verwende **Functional Components** mit Hooks
- Verwende **TypeScript** für Props

```typescript
// ✅ Gut
interface Props {
  title: string;
  onPress: () => void;
}

const MyComponent: React.FC<Props> = ({ title, onPress }) => {
  return <Button title={title} onPress={onPress} />;
};
```

### Naming Conventions

- **Components**: PascalCase (`LoginScreen.tsx`)
- **Contexts**: PascalCase mit Context suffix (`AuthContext.tsx`)
- **Types/Interfaces**: PascalCase (`User`, `Workout`)
- **Variables/Functions**: camelCase (`userName`, `handleLogin`)
- **Constants**: UPPER_SNAKE_CASE (`API_URL`, `MAX_RETRIES`)

## State Management

### Context API

Die App verwendet React Context für globales State Management:

```typescript
// In Component
import { useAuth } from '../contexts/AuthContext';

const MyComponent = () => {
  const { user, login, logout } = useAuth();
  // ...
};
```

### Verfügbare Contexts

1. **AuthContext**
   - `user`: Aktueller Nutzer
   - `login(email, password)`: Login Funktion
   - `register(username, email, password)`: Registrierung
   - `logout()`: Logout Funktion
   - `updateUser(userData)`: User Update

2. **WorkoutContext**
   - `currentWorkout`: Aktuelles Workout
   - `workoutHistory`: Workout Historie
   - `userStats`: Nutzer Statistiken
   - `startWorkout()`: Workout starten
   - `addExercise(exercise)`: Übung hinzufügen
   - `completeWorkout()`: Workout beenden

## Navigation

Die App verwendet **React Navigation** mit Bottom Tabs:

```
Root Navigator (Stack)
├── Auth Stack
│   └── LoginScreen
└── Main Stack (Bottom Tabs)
    ├── HomeScreen
    ├── WorkoutScreen
    ├── LeaderboardScreen
    ├── FeedScreen
    └── ProfileScreen
```

### Navigation zwischen Screens

```typescript
import { useNavigation } from '@react-navigation/native';

const MyComponent = () => {
  const navigation = useNavigation();

  // Zu anderem Screen navigieren
  navigation.navigate('Home');
};
```

## Styling

### Theme

Die App verwendet **React Native Paper** mit einem Custom Dark Theme:

```typescript
const theme = {
  colors: {
    primary: '#FF6B35',    // Orange
    secondary: '#4CAF50',  // Grün
    background: '#121212', // Dark
    surface: '#1e1e1e',    // Dark Gray
  }
};
```

### StyleSheet

Verwende React Native StyleSheet für Styles:

```typescript
const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#121212',
  },
  title: {
    color: '#fff',
    fontSize: 24,
    fontWeight: 'bold',
  },
});
```

## Daten & Storage

### AsyncStorage

Für lokale Datenspeicherung:

```typescript
import AsyncStorage from '@react-native-async-storage/async-storage';

// Daten speichern
await AsyncStorage.setItem('@key', JSON.stringify(data));

// Daten laden
const data = await AsyncStorage.getItem('@key');
if (data) {
  const parsed = JSON.parse(data);
}
```

### Mock Data

Aktuell verwendet die App Mock-Daten. Diese sollten durch echte API-Calls ersetzt werden:

```typescript
// ❌ Aktuell (Mock)
const mockUser = {
  id: '1',
  name: 'Test User',
};

// ✅ Zukünftig (API)
const response = await fetch('https://api.gymconnect.com/users/1');
const user = await response.json();
```

## Testing

### Auf dem Gerät testen

1. Starte den Dev Server: `npm start`
2. Scanne den QR-Code mit Expo Go
3. Die App lädt automatisch neu bei Code-Änderungen

### Debugging

- **Console Logs**: Werden im Terminal angezeigt
- **React DevTools**: `npm install -g react-devtools`
- **Chrome DevTools**: Drücke `m` im Terminal für Dev Menu

## Häufige Probleme & Lösungen

### Problem: "Module not found"
```bash
# Cache löschen und neu installieren
rm -rf node_modules
npm install
npm start -- --clear
```

### Problem: "Port already in use"
```bash
# Anderen Port verwenden
npm start -- --port 19001
```

### Problem: "Unable to resolve module"
```bash
# Expo Cache löschen
expo start -c
```

## Backend Integration

### API Setup (Zukünftig)

Erstelle eine `src/services/api.ts`:

```typescript
const API_URL = 'https://api.gymconnect.com';

export const api = {
  // Auth
  login: async (email: string, password: string) => {
    const response = await fetch(`${API_URL}/auth/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email, password }),
    });
    return response.json();
  },

  // Users
  getUser: async (userId: string) => {
    const response = await fetch(`${API_URL}/users/${userId}`);
    return response.json();
  },

  // Workouts
  createWorkout: async (workout: Workout) => {
    const response = await fetch(`${API_URL}/workouts`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(workout),
    });
    return response.json();
  },
};
```

## Git Workflow

### Branch Strategy

- `main`: Production-ready Code
- `develop`: Development Branch
- `feature/*`: Feature Branches
- `bugfix/*`: Bugfix Branches

### Commit Messages

Verwende aussagekräftige Commit Messages:

```bash
# ✅ Gut
git commit -m "feat: Add workout tracking feature"
git commit -m "fix: Resolve login authentication issue"
git commit -m "docs: Update README with installation steps"

# ❌ Schlecht
git commit -m "update"
git commit -m "fix stuff"
```

### Commit Prefixes

- `feat:` - Neues Feature
- `fix:` - Bugfix
- `docs:` - Dokumentation
- `style:` - Code Formatting
- `refactor:` - Code Refactoring
- `test:` - Tests hinzufügen
- `chore:` - Maintenance Tasks

## Performance Tipps

1. **Verwende `React.memo()` für teure Components**
   ```typescript
   export default React.memo(MyComponent);
   ```

2. **Verwende `useCallback` für Event Handlers**
   ```typescript
   const handlePress = useCallback(() => {
     // ...
   }, [dependencies]);
   ```

3. **Optimiere Listen mit `FlatList`**
   ```typescript
   <FlatList
     data={items}
     renderItem={({ item }) => <Item item={item} />}
     keyExtractor={(item) => item.id}
   />
   ```

4. **Verwende `Image` mit `resizeMode`**
   ```typescript
   <Image
     source={uri}
     resizeMode="cover"
     style={styles.image}
   />
   ```

## Resources

- [React Native Docs](https://reactnative.dev/docs/getting-started)
- [Expo Docs](https://docs.expo.dev/)
- [React Navigation](https://reactnavigation.org/docs/getting-started)
- [React Native Paper](https://callstack.github.io/react-native-paper/)
- [TypeScript Handbook](https://www.typescriptlang.org/docs/)

## Support

Bei Fragen:
- Erstelle ein Issue im Repository
- Kontaktiere das Team auf Slack/Discord
- Dokumentation lesen

---

**Happy Coding!** 🚀
