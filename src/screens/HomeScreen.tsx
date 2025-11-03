import React, { useEffect, useState } from 'react';
import {
  View,
  StyleSheet,
  ScrollView,
  Dimensions,
  TouchableOpacity,
} from 'react-native';
import {
  Text,
  Card,
  Button,
  Avatar,
  ProgressBar,
  Surface,
  Chip,
} from 'react-native-paper';
import { MaterialCommunityIcons } from '@expo/vector-icons';
import { useAuth } from '../contexts/AuthContext';
import { useWorkout } from '../contexts/WorkoutContext';
import { Badge, BadgeRarity } from '../types';

const { width } = Dimensions.get('window');

const HomeScreen = () => {
  const { user } = useAuth();
  const { userStats, loadUserStats, startWorkout } = useWorkout();
  const [motivationalQuote, setMotivationalQuote] = useState('');

  useEffect(() => {
    loadUserStats();
    loadMotivationalQuote();
  }, []);

  const loadMotivationalQuote = () => {
    const quotes = [
      'Jeder Tag ist eine neue Chance, stärker zu werden! 💪',
      'Deine einzige Konkurrenz ist die Person, die du gestern warst!',
      'Der Schmerz von heute ist die Stärke von morgen!',
      'Erfolg ist die Summe kleiner Anstrengungen, die Tag für Tag wiederholt werden!',
      'Dein Körper kann fast alles - es ist dein Geist, den du überzeugen musst!',
    ];
    setMotivationalQuote(quotes[Math.floor(Math.random() * quotes.length)]);
  };

  const recentBadges: Badge[] = [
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
      name: 'Cardio-Meister',
      description: '50km gelaufen',
      icon: 'run',
      rarity: BadgeRarity.COMMON,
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

  return (
    <ScrollView style={styles.container}>
      <View style={styles.header}>
        <View style={styles.userInfo}>
          <Avatar.Text
            size={50}
            label={user?.displayName?.substring(0, 2).toUpperCase() || 'U'}
            style={styles.avatar}
          />
          <View style={styles.userText}>
            <Text variant="titleLarge" style={styles.userName}>
              Hallo, {user?.displayName}! 👋
            </Text>
            <Text variant="bodyMedium" style={styles.userGym}>
              {user?.gymName || 'Kein Studio ausgewählt'}
            </Text>
          </View>
        </View>
      </View>

      {/* Motivational Quote */}
      <Card style={styles.motivationCard} mode="elevated">
        <Card.Content style={styles.motivationContent}>
          <MaterialCommunityIcons name="lightbulb" size={24} color="#FFD700" />
          <Text variant="bodyLarge" style={styles.motivationText}>
            {motivationalQuote}
          </Text>
        </Card.Content>
      </Card>

      {/* Streak Tracker */}
      <Surface style={styles.streakCard} elevation={2}>
        <View style={styles.streakHeader}>
          <MaterialCommunityIcons name="fire" size={32} color="#FF5722" />
          <View style={styles.streakInfo}>
            <Text variant="headlineMedium" style={styles.streakNumber}>
              {user?.streak || 0}
            </Text>
            <Text variant="bodyMedium" style={styles.streakLabel}>
              Tage Streak
            </Text>
          </View>
        </View>
        <Text variant="bodySmall" style={styles.streakSubtext}>
          Trainiere heute, um deinen Streak fortzusetzen!
        </Text>
        <ProgressBar
          progress={(user?.streak || 0) / 30}
          color="#FF5722"
          style={styles.progressBar}
        />
      </Surface>

      {/* Stats Overview */}
      <View style={styles.statsContainer}>
        <Surface style={styles.statCard} elevation={1}>
          <MaterialCommunityIcons name="dumbbell" size={32} color="#4CAF50" />
          <Text variant="headlineSmall" style={styles.statNumber}>
            {userStats?.totalWorkouts || 0}
          </Text>
          <Text variant="bodySmall" style={styles.statLabel}>
            Workouts
          </Text>
        </Surface>

        <Surface style={styles.statCard} elevation={1}>
          <MaterialCommunityIcons name="weight-kilogram" size={32} color="#2196F3" />
          <Text variant="headlineSmall" style={styles.statNumber}>
            {(userStats?.totalWeight || 0).toLocaleString()}
          </Text>
          <Text variant="bodySmall" style={styles.statLabel}>
            kg bewegt
          </Text>
        </Surface>

        <Surface style={styles.statCard} elevation={1}>
          <MaterialCommunityIcons name="trophy" size={32} color="#FFD700" />
          <Text variant="headlineSmall" style={styles.statNumber}>
            {user?.badges?.length || 0}
          </Text>
          <Text variant="bodySmall" style={styles.statLabel}>
            Badges
          </Text>
        </Surface>
      </View>

      {/* Quick Actions */}
      <View style={styles.actionsContainer}>
        <Button
          mode="contained"
          onPress={startWorkout}
          icon="plus"
          style={styles.primaryButton}
          buttonColor="#FF6B35"
          contentStyle={styles.buttonContent}
        >
          Workout starten
        </Button>

        <View style={styles.secondaryActions}>
          <Button
            mode="outlined"
            icon="account-group"
            style={styles.secondaryButton}
            textColor="#FF6B35"
          >
            Gym-Mates
          </Button>
          <Button
            mode="outlined"
            icon="hand-back-right"
            style={styles.secondaryButton}
            textColor="#FF6B35"
          >
            Spotting
          </Button>
        </View>
      </View>

      {/* Recent Badges */}
      {recentBadges.length > 0 && (
        <View style={styles.badgesSection}>
          <Text variant="titleLarge" style={styles.sectionTitle}>
            Neueste Erfolge 🏆
          </Text>
          <ScrollView horizontal showsHorizontalScrollIndicator={false}>
            {recentBadges.map((badge) => (
              <Card key={badge.id} style={styles.badgeCard} mode="elevated">
                <Card.Content style={styles.badgeContent}>
                  <View
                    style={[
                      styles.badgeIcon,
                      { backgroundColor: getBadgeColor(badge.rarity) },
                    ]}
                  >
                    <MaterialCommunityIcons
                      name={badge.icon as any}
                      size={32}
                      color="#fff"
                    />
                  </View>
                  <Text variant="bodyMedium" style={styles.badgeName}>
                    {badge.name}
                  </Text>
                  <Chip
                    style={[
                      styles.rarityChip,
                      { backgroundColor: getBadgeColor(badge.rarity) },
                    ]}
                    textStyle={styles.rarityText}
                  >
                    {badge.rarity}
                  </Chip>
                </Card.Content>
              </Card>
            ))}
          </ScrollView>
        </View>
      )}

      {/* Today's Challenge */}
      <Card style={styles.challengeCard} mode="elevated">
        <Card.Content>
          <View style={styles.challengeHeader}>
            <MaterialCommunityIcons name="target" size={24} color="#FF6B35" />
            <Text variant="titleMedium" style={styles.challengeTitle}>
              Tages-Challenge
            </Text>
          </View>
          <Text variant="bodyLarge" style={styles.challengeText}>
            Absolviere ein 30-minütiges Training
          </Text>
          <View style={styles.challengeProgress}>
            <Text variant="bodySmall" style={styles.challengeLabel}>
              Fortschritt
            </Text>
            <ProgressBar
              progress={0.6}
              color="#4CAF50"
              style={styles.challengeBar}
            />
            <Text variant="bodySmall" style={styles.challengePercentage}>
              60%
            </Text>
          </View>
        </Card.Content>
      </Card>

      <View style={styles.bottomSpacing} />
    </ScrollView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#121212',
  },
  header: {
    padding: 20,
    paddingTop: 10,
  },
  userInfo: {
    flexDirection: 'row',
    alignItems: 'center',
  },
  avatar: {
    backgroundColor: '#FF6B35',
  },
  userText: {
    marginLeft: 16,
    flex: 1,
  },
  userName: {
    color: '#fff',
    fontWeight: 'bold',
  },
  userGym: {
    color: '#999',
    marginTop: 4,
  },
  motivationCard: {
    margin: 20,
    marginTop: 0,
    backgroundColor: '#1e1e1e',
  },
  motivationContent: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 12,
  },
  motivationText: {
    color: '#fff',
    flex: 1,
  },
  streakCard: {
    margin: 20,
    marginTop: 10,
    padding: 20,
    backgroundColor: '#1e1e1e',
    borderRadius: 12,
  },
  streakHeader: {
    flexDirection: 'row',
    alignItems: 'center',
    marginBottom: 12,
  },
  streakInfo: {
    marginLeft: 16,
  },
  streakNumber: {
    color: '#fff',
    fontWeight: 'bold',
  },
  streakLabel: {
    color: '#999',
  },
  streakSubtext: {
    color: '#999',
    marginBottom: 12,
  },
  progressBar: {
    height: 8,
    borderRadius: 4,
  },
  statsContainer: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    paddingHorizontal: 20,
    marginBottom: 20,
  },
  statCard: {
    flex: 1,
    padding: 16,
    margin: 4,
    backgroundColor: '#1e1e1e',
    borderRadius: 12,
    alignItems: 'center',
  },
  statNumber: {
    color: '#fff',
    fontWeight: 'bold',
    marginTop: 8,
  },
  statLabel: {
    color: '#999',
    marginTop: 4,
  },
  actionsContainer: {
    paddingHorizontal: 20,
    marginBottom: 20,
  },
  primaryButton: {
    marginBottom: 12,
  },
  buttonContent: {
    paddingVertical: 8,
  },
  secondaryActions: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    gap: 12,
  },
  secondaryButton: {
    flex: 1,
    borderColor: '#FF6B35',
  },
  badgesSection: {
    paddingLeft: 20,
    marginBottom: 20,
  },
  sectionTitle: {
    color: '#fff',
    fontWeight: 'bold',
    marginBottom: 12,
  },
  badgeCard: {
    width: 150,
    marginRight: 12,
    backgroundColor: '#1e1e1e',
  },
  badgeContent: {
    alignItems: 'center',
  },
  badgeIcon: {
    width: 60,
    height: 60,
    borderRadius: 30,
    justifyContent: 'center',
    alignItems: 'center',
    marginBottom: 8,
  },
  badgeName: {
    color: '#fff',
    textAlign: 'center',
    marginBottom: 8,
  },
  rarityChip: {
    height: 24,
  },
  rarityText: {
    fontSize: 10,
    color: '#fff',
  },
  challengeCard: {
    margin: 20,
    marginTop: 0,
    backgroundColor: '#1e1e1e',
  },
  challengeHeader: {
    flexDirection: 'row',
    alignItems: 'center',
    marginBottom: 12,
    gap: 8,
  },
  challengeTitle: {
    color: '#fff',
    fontWeight: 'bold',
  },
  challengeText: {
    color: '#fff',
    marginBottom: 16,
  },
  challengeProgress: {
    gap: 8,
  },
  challengeLabel: {
    color: '#999',
  },
  challengeBar: {
    height: 8,
    borderRadius: 4,
  },
  challengePercentage: {
    color: '#4CAF50',
    textAlign: 'right',
  },
  bottomSpacing: {
    height: 20,
  },
});

export default HomeScreen;
