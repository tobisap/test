import React, { useState } from 'react';
import {
  View,
  StyleSheet,
  KeyboardAvoidingView,
  Platform,
  Image,
} from 'react-native';
import {
  Text,
  TextInput,
  Button,
  Surface,
  Snackbar,
} from 'react-native-paper';
import { MaterialCommunityIcons } from '@expo/vector-icons';
import { useAuth } from '../contexts/AuthContext';

const LoginScreen = () => {
  const { login, register } = useAuth();
  const [isLogin, setIsLogin] = useState(true);
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [username, setUsername] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [snackbarVisible, setSnackbarVisible] = useState(false);

  const handleAuth = async () => {
    if (!email || !password || (!isLogin && !username)) {
      setError('Bitte alle Felder ausfüllen');
      setSnackbarVisible(true);
      return;
    }

    setLoading(true);
    try {
      if (isLogin) {
        await login(email, password);
      } else {
        await register(username, email, password);
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Ein Fehler ist aufgetreten');
      setSnackbarVisible(true);
    } finally {
      setLoading(false);
    }
  };

  return (
    <KeyboardAvoidingView
      style={styles.container}
      behavior={Platform.OS === 'ios' ? 'padding' : 'height'}
    >
      <View style={styles.content}>
        <View style={styles.header}>
          <MaterialCommunityIcons name="dumbbell" size={60} color="#FF6B35" />
          <Text variant="headlineLarge" style={styles.title}>
            GymConnect
          </Text>
          <Text variant="bodyMedium" style={styles.subtitle}>
            Deine Fitness-Community
          </Text>
        </View>

        <Surface style={styles.formContainer} elevation={4}>
          {!isLogin && (
            <TextInput
              label="Benutzername"
              value={username}
              onChangeText={setUsername}
              mode="outlined"
              style={styles.input}
              left={<TextInput.Icon icon="account" />}
              theme={{ colors: { primary: '#FF6B35' } }}
            />
          )}
          <TextInput
            label="E-Mail"
            value={email}
            onChangeText={setEmail}
            mode="outlined"
            keyboardType="email-address"
            autoCapitalize="none"
            style={styles.input}
            left={<TextInput.Icon icon="email" />}
            theme={{ colors: { primary: '#FF6B35' } }}
          />
          <TextInput
            label="Passwort"
            value={password}
            onChangeText={setPassword}
            mode="outlined"
            secureTextEntry
            style={styles.input}
            left={<TextInput.Icon icon="lock" />}
            theme={{ colors: { primary: '#FF6B35' } }}
          />

          <Button
            mode="contained"
            onPress={handleAuth}
            loading={loading}
            disabled={loading}
            style={styles.button}
            buttonColor="#FF6B35"
          >
            {isLogin ? 'Anmelden' : 'Registrieren'}
          </Button>

          <Button
            mode="text"
            onPress={() => setIsLogin(!isLogin)}
            style={styles.switchButton}
            textColor="#FF6B35"
          >
            {isLogin
              ? 'Noch kein Konto? Registrieren'
              : 'Bereits registriert? Anmelden'}
          </Button>
        </Surface>

        <View style={styles.features}>
          <View style={styles.featureItem}>
            <MaterialCommunityIcons name="trophy" size={24} color="#FFD700" />
            <Text variant="bodySmall" style={styles.featureText}>
              Bestenlisten
            </Text>
          </View>
          <View style={styles.featureItem}>
            <MaterialCommunityIcons
              name="account-group"
              size={24}
              color="#4CAF50"
            />
            <Text variant="bodySmall" style={styles.featureText}>
              Community
            </Text>
          </View>
          <View style={styles.featureItem}>
            <MaterialCommunityIcons name="fire" size={24} color="#FF5722" />
            <Text variant="bodySmall" style={styles.featureText}>
              Motivation
            </Text>
          </View>
        </View>
      </View>

      <Snackbar
        visible={snackbarVisible}
        onDismiss={() => setSnackbarVisible(false)}
        duration={3000}
        action={{
          label: 'OK',
          onPress: () => setSnackbarVisible(false),
        }}
      >
        {error}
      </Snackbar>
    </KeyboardAvoidingView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#121212',
  },
  content: {
    flex: 1,
    justifyContent: 'center',
    padding: 20,
  },
  header: {
    alignItems: 'center',
    marginBottom: 40,
  },
  title: {
    color: '#fff',
    fontWeight: 'bold',
    marginTop: 16,
  },
  subtitle: {
    color: '#999',
    marginTop: 8,
  },
  formContainer: {
    padding: 20,
    borderRadius: 16,
    backgroundColor: '#1e1e1e',
  },
  input: {
    marginBottom: 16,
    backgroundColor: '#2a2a2a',
  },
  button: {
    marginTop: 8,
    paddingVertical: 6,
  },
  switchButton: {
    marginTop: 12,
  },
  features: {
    flexDirection: 'row',
    justifyContent: 'space-around',
    marginTop: 40,
    paddingHorizontal: 20,
  },
  featureItem: {
    alignItems: 'center',
  },
  featureText: {
    color: '#999',
    marginTop: 8,
  },
});

export default LoginScreen;
