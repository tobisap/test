import React, { useState } from 'react';
import {
  View,
  StyleSheet,
  ScrollView,
  TouchableOpacity,
  Dimensions,
} from 'react-native';
import {
  Text,
  Avatar,
  Button,
  Card,
  Surface,
  Chip,
  Divider,
  Switch,
  Dialog,
  Portal,
} from 'react-native-paper';
import { MaterialCommunityIcons } from '@expo/vector-icons';
import { useAuth } from '../contexts/AuthContext';
import { useWorkout } from '../contexts/WorkoutContext';
import { Badge, BadgeRarity } from '../types';

const { width } = Dimensions.get('window');

const ProfileScreen = () => {
  const { user, logout, updateUser } = useAuth();
  const { userStats } = useWorkout();
  const [showLogoutDialog, setShowLogoutDialog] = useState(false);
  const [notificationsEnabled, setNotificationsEnabled] = useState(true);

  const badges: Badge[] = [
    {
      id: '1',
      name: '7-Tage-Streak',
      description: '7 Tage in Folge trainiert',
      icon: 'fire',
      rarity: BadgeRarity.RARE,
      unlockedAt: new Date(),
    },
    {
      id: '2',
      name: 'Erste Schritte',
      description: 'Erstes Workout abgeschlossen',
      icon: 'walk',
      rarity: BadgeRarity.COMMON,
      unlockedAt: new Date(),
    },
    {
      id: '3',
      name: 'Cardio-König',
      description: '50km gelaufen',
      icon: 'run-fast',
      rarity: BadgeRarity.EPIC,
      unlockedAt: new Date(),
    },
    {
      id: '4',
      name: '100kg Club',
      description: '100kg beim Bankdrücken',
      icon: 'weight-lifter',
      rarity: BadgeRarity.LEGENDARY,
      unlockedAt: new Date(),
    },
  ];

  const getBadgeColor = (rarity: BadgeRarity) => {
    switch (rarity) {
      case BadgeRarity.COMMON:
        return '#B0BEC5';
      case BadgeRarity.RARE:
        return '#42A5F5';
      case BadgeRarity.EPIC:
        return '#AB47BC';
      case BadgeRarity.LEGENDARY:
        return '#FFD700';
      default:
        return '#666';
    }
  };

  const handleLogout = async () => {
    await logout();
    setShowLogoutDialog(false);
  };

  return (
    <ScrollView style={styles.container}>
      {/* Profile Header */}
      <View style={styles.header}>
        <Avatar.Text
          size={100}
          label={user?.displayName?.substring(0, 2).toUpperCase() || 'U'}
          style={styles.avatar}
        />
        <Text variant="headlineMedium" style={styles.userName}>
          {user?.displayName}
        </Text>
        <Text variant="bodyMedium" style={styles.userEmail}>
          @{user?.username}
        </Text>
        <Text variant="bodyMedium" style={styles.userGym}>
          📍 {user?.gymName || 'Kein Studio ausgewählt'}
        </Text>

        <View style={styles.streakBadge}>
          <MaterialCommunityIcons name="fire" size={24} color="#FF5722" />
          <Text variant="titleLarge" style={styles.streakText}>
            {user?.streak || 0} Tage Streak
          </Text>
        </View>
      </View>

      {/* Stats Grid */}
      <View style={styles.statsGrid}>
        <Surface style={styles.statBox} elevation={2}>
          <Text variant="headlineMedium" style={styles.statNumber}>
            {user?.totalWorkouts || 0}
          </Text>
          <Text variant="bodySmall" style={styles.statLabel}>
            Workouts
          </Text>
        </Surface>

        <Surface style={styles.statBox} elevation={2}>
          <Text variant="headlineMedium" style={styles.statNumber}>
            {(userStats?.totalWeight || 0).toLocaleString()}
          </Text>
          <Text variant="bodySmall" style={styles.statLabel}>
            kg bewegt
          </Text>
        </Surface>

        <Surface style={styles.statBox} elevation={2}>
          <Text variant="headlineMedium" style={styles.statNumber}>
            {badges.length}
          </Text>
          <Text variant="bodySmall" style={styles.statLabel}>
            Badges
          </Text>
        </Surface>

        <Surface style={styles.statBox} elevation={2}>
          <Text variant="headlineMedium" style={styles.statNumber}>
            #12
          </Text>
          <Text variant="bodySmall" style={styles.statLabel}>
            Rang
          </Text>
        </Surface>
      </View>

      {/* Badges Section */}
      <View style={styles.section}>
        <View style={styles.sectionHeader}>
          <Text variant="titleLarge" style={styles.sectionTitle}>
            Badges 🏆
          </Text>
          <Chip style={styles.countChip} textStyle={styles.countChipText}>
            {badges.length}
          </Chip>
        </View>

        <View style={styles.badgesGrid}>
          {badges.map((badge) => (
            <TouchableOpacity key={badge.id} style={styles.badgeItem}>
              <View
                style={[
                  styles.badgeIconContainer,
                  { backgroundColor: getBadgeColor(badge.rarity) },
                ]}
              >
                <MaterialCommunityIcons
                  name={badge.icon as any}
                  size={32}
                  color="#fff"
                />
              </View>
              <Text variant="bodySmall" style={styles.badgeItemName}>
                {badge.name}
              </Text>
              <View
                style={[
                  styles.rarityDot,
                  { backgroundColor: getBadgeColor(badge.rarity) },
                ]}
              />
            </TouchableOpacity>
          ))}
        </View>
      </View>

      {/* Personal Bests */}
      <View style={styles.section}>
        <Text variant="titleLarge" style={styles.sectionTitle}>
          Persönliche Bestleistungen 💪
        </Text>

        <Card style={styles.pbCard} mode="elevated">
          <Card.Content>
            <View style={styles.pbItem}>
              <View style={styles.pbLeft}>
                <MaterialCommunityIcons
                  name="weight-lifter"
                  size={24}
                  color="#FF6B35"
                />
                <Text variant="bodyLarge" style={styles.pbExercise}>
                  Bankdrücken
                </Text>
              </View>
              <Text variant="titleMedium" style={styles.pbValue}>
                125kg
              </Text>
            </View>
            <Divider style={styles.pbDivider} />
            <View style={styles.pbItem}>
              <View style={styles.pbLeft}>
                <MaterialCommunityIcons name="run" size={24} color="#4CAF50" />
                <Text variant="bodyLarge" style={styles.pbExercise}>
                  5km Lauf
                </Text>
              </View>
              <Text variant="titleMedium" style={styles.pbValue}>
                22:15
              </Text>
            </View>
            <Divider style={styles.pbDivider} />
            <View style={styles.pbItem}>
              <View style={styles.pbLeft}>
                <MaterialCommunityIcons
                  name="weight"
                  size={24}
                  color="#2196F3"
                />
                <Text variant="bodyLarge" style={styles.pbExercise}>
                  Kniebeugen
                </Text>
              </View>
              <Text variant="titleMedium" style={styles.pbValue}>
                140kg
              </Text>
            </View>
          </Card.Content>
        </Card>
      </View>

      {/* Settings */}
      <View style={styles.section}>
        <Text variant="titleLarge" style={styles.sectionTitle}>
          Einstellungen ⚙️
        </Text>

        <Card style={styles.settingsCard} mode="elevated">
          <Card.Content>
            <TouchableOpacity style={styles.settingItem}>
              <View style={styles.settingLeft}>
                <MaterialCommunityIcons
                  name="account-edit"
                  size={24}
                  color="#FF6B35"
                />
                <Text variant="bodyLarge" style={styles.settingText}>
                  Profil bearbeiten
                </Text>
              </View>
              <MaterialCommunityIcons
                name="chevron-right"
                size={24}
                color="#999"
              />
            </TouchableOpacity>

            <Divider style={styles.settingDivider} />

            <TouchableOpacity style={styles.settingItem}>
              <View style={styles.settingLeft}>
                <MaterialCommunityIcons
                  name="dumbbell"
                  size={24}
                  color="#4CAF50"
                />
                <Text variant="bodyLarge" style={styles.settingText}>
                  Studio ändern
                </Text>
              </View>
              <MaterialCommunityIcons
                name="chevron-right"
                size={24}
                color="#999"
              />
            </TouchableOpacity>

            <Divider style={styles.settingDivider} />

            <View style={styles.settingItem}>
              <View style={styles.settingLeft}>
                <MaterialCommunityIcons
                  name="bell"
                  size={24}
                  color="#2196F3"
                />
                <Text variant="bodyLarge" style={styles.settingText}>
                  Push-Benachrichtigungen
                </Text>
              </View>
              <Switch
                value={notificationsEnabled}
                onValueChange={setNotificationsEnabled}
                color="#FF6B35"
              />
            </View>

            <Divider style={styles.settingDivider} />

            <TouchableOpacity style={styles.settingItem}>
              <View style={styles.settingLeft}>
                <MaterialCommunityIcons name="crown" size={24} color="#FFD700" />
                <View>
                  <Text variant="bodyLarge" style={styles.settingText}>
                    Premium
                  </Text>
                  <Text variant="bodySmall" style={styles.settingSubtext}>
                    Erweiterte Features freischalten
                  </Text>
                </View>
              </View>
              <Chip style={styles.premiumChip} textStyle={styles.premiumChipText}>
                Upgrade
              </Chip>
            </TouchableOpacity>
          </Card.Content>
        </Card>
      </View>

      {/* Logout Button */}
      <View style={styles.logoutSection}>
        <Button
          mode="outlined"
          onPress={() => setShowLogoutDialog(true)}
          icon="logout"
          textColor="#F44336"
          style={styles.logoutButton}
        >
          Abmelden
        </Button>
      </View>

      <View style={styles.bottomSpacing} />

      {/* Logout Confirmation Dialog */}
      <Portal>
        <Dialog
          visible={showLogoutDialog}
          onDismiss={() => setShowLogoutDialog(false)}
          style={styles.dialog}
        >
          <Dialog.Title style={styles.dialogTitle}>Abmelden?</Dialog.Title>
          <Dialog.Content>
            <Text variant="bodyMedium" style={styles.dialogText}>
              Bist du sicher, dass du dich abmelden möchtest?
            </Text>
          </Dialog.Content>
          <Dialog.Actions>
            <Button
              onPress={() => setShowLogoutDialog(false)}
              textColor="#999"
            >
              Abbrechen
            </Button>
            <Button onPress={handleLogout} textColor="#F44336">
              Abmelden
            </Button>
          </Dialog.Actions>
        </Dialog>
      </Portal>
    </ScrollView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#121212',
  },
  header: {
    alignItems: 'center',
    padding: 20,
    paddingTop: 30,
  },
  avatar: {
    backgroundColor: '#FF6B35',
    marginBottom: 16,
  },
  userName: {
    color: '#fff',
    fontWeight: 'bold',
  },
  userEmail: {
    color: '#999',
    marginTop: 4,
  },
  userGym: {
    color: '#999',
    marginTop: 8,
  },
  streakBadge: {
    flexDirection: 'row',
    alignItems: 'center',
    backgroundColor: '#2a2a2a',
    paddingHorizontal: 20,
    paddingVertical: 10,
    borderRadius: 25,
    marginTop: 16,
    gap: 8,
  },
  streakText: {
    color: '#fff',
    fontWeight: 'bold',
  },
  statsGrid: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    paddingHorizontal: 20,
    gap: 12,
  },
  statBox: {
    flex: 1,
    minWidth: (width - 56) / 2,
    backgroundColor: '#1e1e1e',
    padding: 16,
    borderRadius: 12,
    alignItems: 'center',
  },
  statNumber: {
    color: '#FF6B35',
    fontWeight: 'bold',
  },
  statLabel: {
    color: '#999',
    marginTop: 4,
  },
  section: {
    padding: 20,
  },
  sectionHeader: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: 16,
  },
  sectionTitle: {
    color: '#fff',
    fontWeight: 'bold',
  },
  countChip: {
    backgroundColor: '#2a2a2a',
    height: 28,
  },
  countChipText: {
    fontSize: 12,
  },
  badgesGrid: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    gap: 16,
  },
  badgeItem: {
    width: (width - 72) / 4,
    alignItems: 'center',
  },
  badgeIconContainer: {
    width: 60,
    height: 60,
    borderRadius: 30,
    justifyContent: 'center',
    alignItems: 'center',
    marginBottom: 8,
  },
  badgeItemName: {
    color: '#fff',
    textAlign: 'center',
    fontSize: 10,
  },
  rarityDot: {
    width: 6,
    height: 6,
    borderRadius: 3,
    marginTop: 4,
  },
  pbCard: {
    backgroundColor: '#1e1e1e',
  },
  pbItem: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    paddingVertical: 12,
  },
  pbLeft: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 12,
  },
  pbExercise: {
    color: '#fff',
  },
  pbValue: {
    color: '#FF6B35',
    fontWeight: 'bold',
  },
  pbDivider: {
    backgroundColor: '#333',
  },
  settingsCard: {
    backgroundColor: '#1e1e1e',
  },
  settingItem: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    paddingVertical: 12,
  },
  settingLeft: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 12,
    flex: 1,
  },
  settingText: {
    color: '#fff',
  },
  settingSubtext: {
    color: '#999',
    marginTop: 2,
  },
  settingDivider: {
    backgroundColor: '#333',
  },
  premiumChip: {
    backgroundColor: '#FFD700',
  },
  premiumChipText: {
    color: '#000',
    fontWeight: 'bold',
  },
  logoutSection: {
    paddingHorizontal: 20,
    paddingBottom: 20,
  },
  logoutButton: {
    borderColor: '#F44336',
  },
  bottomSpacing: {
    height: 20,
  },
  dialog: {
    backgroundColor: '#1e1e1e',
  },
  dialogTitle: {
    color: '#fff',
  },
  dialogText: {
    color: '#999',
  },
});

export default ProfileScreen;
