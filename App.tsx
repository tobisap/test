import React from 'react';
import { StatusBar } from 'expo-status-bar';
import { SafeAreaProvider } from 'react-native-safe-area-context';
import { Provider as PaperProvider, MD3DarkTheme } from 'react-native-paper';
import { AuthProvider } from './src/contexts/AuthContext';
import { WorkoutProvider } from './src/contexts/WorkoutContext';
import { AppNavigator } from './src/navigation/AppNavigator';

const theme = {
  ...MD3DarkTheme,
  colors: {
    ...MD3DarkTheme.colors,
    primary: '#FF6B35',
    secondary: '#4CAF50',
    tertiary: '#2196F3',
    background: '#121212',
    surface: '#1e1e1e',
    surfaceVariant: '#2a2a2a',
    error: '#F44336',
    onPrimary: '#ffffff',
    onSecondary: '#ffffff',
    onBackground: '#ffffff',
    onSurface: '#ffffff',
  },
};

export default function App() {
  return (
    <SafeAreaProvider>
      <PaperProvider theme={theme}>
        <AuthProvider>
          <WorkoutProvider>
            <AppNavigator />
            <StatusBar style="light" />
          </WorkoutProvider>
        </AuthProvider>
      </PaperProvider>
    </SafeAreaProvider>
  );
}
