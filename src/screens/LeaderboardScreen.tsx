import React, { useState, useEffect } from 'react';
import {
  View,
  StyleSheet,
  ScrollView,
  TouchableOpacity,
  Dimensions,
} from 'react-native';
import {
  Text,
  Card,
  Avatar,
  Chip,
  SegmentedButtons,
  Surface,
} from 'react-native-paper';
import { MaterialCommunityIcons } from '@expo/vector-icons';
import {
  LeaderboardEntry,
  LeaderboardType,
  LeaderboardPeriod,
  ExerciseCategory,
} from '../types';
import { useAuth } from '../contexts/AuthContext';

const { width } = Dimensions.get('window');

const LeaderboardScreen = () => {
  const { user } = useAuth();
  const [leaderboardType, setLeaderboardType] = useState<LeaderboardType>(
    LeaderboardType.GYM
  );
  const [period, setPeriod] = useState<LeaderboardPeriod>(
    LeaderboardPeriod.WEEKLY
  );
  const [selectedCategory, setSelectedCategory] = useState<ExerciseCategory>(
    ExerciseCategory.CHEST
  );

  // Mock data - In production, this would come from your API
  const [leaderboard, setLeaderboard] = useState<LeaderboardEntry[]>([
    {
      userId: '1',
      userName: 'Max Power',
      userAvatar: undefined,
      score: 150,
      rank: 1,
      exerciseName: 'Bankdrücken',
      date: new Date(),
      change: 2,
    },
    {
      userId: '2',
      userName: 'Sarah Strong',
      userAvatar: undefined,
      score: 140,
      rank: 2,
      exerciseName: 'Bankdrücken',
      date: new Date(),
      change: -1,
    },
    {
      userId: '3',
      userName: 'Tom Trainer',
      userAvatar: undefined,
      score: 135,
      rank: 3,
      exerciseName: 'Bankdrücken',
      date: new Date(),
      change: 1,
    },
    {
      userId: user?.id || '4',
      userName: user?.displayName || 'You',
      userAvatar: user?.avatar,
      score: 125,
      rank: 4,
      exerciseName: 'Bankdrücken',
      date: new Date(),
      change: 0,
    },
    {
      userId: '5',
      userName: 'Lisa Lift',
      userAvatar: undefined,
      score: 120,
      rank: 5,
      exerciseName: 'Bankdrücken',
      date: new Date(),
      change: 3,
    },
  ]);

  const getRankColor = (rank: number) => {
    switch (rank) {
      case 1:
        return '#FFD700'; // Gold
      case 2:
        return '#C0C0C0'; // Silver
      case 3:
        return '#CD7F32'; // Bronze
      default:
        return '#666';
    }
  };

  const getRankIcon = (rank: number) => {
    switch (rank) {
      case 1:
        return 'trophy';
      case 2:
        return 'trophy-outline';
      case 3:
        return 'trophy-outline';
      default:
        return 'medal-outline';
    }
  };

  const getChangeIcon = (change?: number) => {
    if (!change || change === 0) return 'minus';
    return change > 0 ? 'arrow-up' : 'arrow-down';
  };

  const getChangeColor = (change?: number) => {
    if (!change || change === 0) return '#666';
    return change > 0 ? '#4CAF50' : '#F44336';
  };

  const isCurrentUser = (userId: string) => userId === user?.id;

  return (
    <View style={styles.container}>
      {/* Header */}
      <View style={styles.header}>
        <Text variant="headlineMedium" style={styles.title}>
          Bestenliste 🏆
        </Text>
        <Text variant="bodyMedium" style={styles.subtitle}>
          Messe dich mit der Community
        </Text>
      </View>

      {/* Type Selector */}
      <View style={styles.typeSelector}>
        <SegmentedButtons
          value={leaderboardType}
          onValueChange={(value) => setLeaderboardType(value as LeaderboardType)}
          buttons={[
            {
              value: LeaderboardType.GYM,
              label: 'Studio',
              icon: 'home',
            },
            {
              value: LeaderboardType.LOCAL,
              label: 'Lokal',
              icon: 'map-marker',
            },
            {
              value: LeaderboardType.GLOBAL,
              label: 'Global',
              icon: 'earth',
            },
          ]}
          style={styles.segmentedButtons}
          theme={{
            colors: {
              secondaryContainer: '#FF6B35',
              onSecondaryContainer: '#fff',
            },
          }}
        />
      </View>

      {/* Period Selector */}
      <ScrollView
        horizontal
        showsHorizontalScrollIndicator={false}
        style={styles.periodSelector}
      >
        {Object.values(LeaderboardPeriod).map((p) => (
          <Chip
            key={p}
            selected={period === p}
            onPress={() => setPeriod(p)}
            style={styles.periodChip}
            selectedColor="#FF6B35"
          >
            {p === LeaderboardPeriod.DAILY
              ? 'Heute'
              : p === LeaderboardPeriod.WEEKLY
              ? 'Woche'
              : p === LeaderboardPeriod.MONTHLY
              ? 'Monat'
              : 'Gesamt'}
          </Chip>
        ))}
      </ScrollView>

      {/* Category Selector */}
      <ScrollView
        horizontal
        showsHorizontalScrollIndicator={false}
        style={styles.categorySelector}
      >
        {Object.values(ExerciseCategory).map((category) => (
          <Chip
            key={category}
            selected={selectedCategory === category}
            onPress={() => setSelectedCategory(category)}
            style={styles.categoryChip}
            selectedColor="#FF6B35"
          >
            {category}
          </Chip>
        ))}
      </ScrollView>

      {/* Top 3 Podium */}
      {leaderboard.length >= 3 && (
        <View style={styles.podium}>
          {/* 2nd Place */}
          <TouchableOpacity style={styles.podiumPlace}>
            <MaterialCommunityIcons
              name={getRankIcon(2)}
              size={32}
              color={getRankColor(2)}
            />
            <Avatar.Text
              size={50}
              label={leaderboard[1].userName.substring(0, 2).toUpperCase()}
              style={[styles.podiumAvatar, { backgroundColor: '#2196F3' }]}
            />
            <Text variant="bodyMedium" style={styles.podiumName}>
              {leaderboard[1].userName}
            </Text>
            <Text variant="titleMedium" style={styles.podiumScore}>
              {leaderboard[1].score}kg
            </Text>
            <Surface style={[styles.podiumRank, { height: 80 }]} elevation={2}>
              <Text variant="titleLarge" style={styles.rankNumber}>
                2
              </Text>
            </Surface>
          </TouchableOpacity>

          {/* 1st Place */}
          <TouchableOpacity style={styles.podiumPlace}>
            <MaterialCommunityIcons
              name={getRankIcon(1)}
              size={40}
              color={getRankColor(1)}
            />
            <Avatar.Text
              size={60}
              label={leaderboard[0].userName.substring(0, 2).toUpperCase()}
              style={[styles.podiumAvatar, { backgroundColor: '#FFD700' }]}
            />
            <Text variant="bodyMedium" style={styles.podiumName}>
              {leaderboard[0].userName}
            </Text>
            <Text variant="titleLarge" style={styles.podiumScore}>
              {leaderboard[0].score}kg
            </Text>
            <Surface style={[styles.podiumRank, { height: 100 }]} elevation={2}>
              <Text variant="titleLarge" style={styles.rankNumber}>
                1
              </Text>
            </Surface>
          </TouchableOpacity>

          {/* 3rd Place */}
          <TouchableOpacity style={styles.podiumPlace}>
            <MaterialCommunityIcons
              name={getRankIcon(3)}
              size={32}
              color={getRankColor(3)}
            />
            <Avatar.Text
              size={50}
              label={leaderboard[2].userName.substring(0, 2).toUpperCase()}
              style={[styles.podiumAvatar, { backgroundColor: '#CD7F32' }]}
            />
            <Text variant="bodyMedium" style={styles.podiumName}>
              {leaderboard[2].userName}
            </Text>
            <Text variant="titleMedium" style={styles.podiumScore}>
              {leaderboard[2].score}kg
            </Text>
            <Surface style={[styles.podiumRank, { height: 60 }]} elevation={2}>
              <Text variant="titleLarge" style={styles.rankNumber}>
                3
              </Text>
            </Surface>
          </TouchableOpacity>
        </View>
      )}

      {/* Leaderboard List */}
      <ScrollView style={styles.leaderboardList}>
        <Text variant="titleMedium" style={styles.listTitle}>
          Alle Platzierungen
        </Text>
        {leaderboard.map((entry) => (
          <Card
            key={entry.userId}
            style={[
              styles.entryCard,
              isCurrentUser(entry.userId) && styles.currentUserCard,
            ]}
            mode="elevated"
          >
            <Card.Content style={styles.entryContent}>
              <View style={styles.entryLeft}>
                <View
                  style={[
                    styles.rankBadge,
                    { backgroundColor: getRankColor(entry.rank) },
                  ]}
                >
                  <Text variant="titleMedium" style={styles.entryRank}>
                    {entry.rank}
                  </Text>
                </View>
                <Avatar.Text
                  size={40}
                  label={entry.userName.substring(0, 2).toUpperCase()}
                  style={styles.entryAvatar}
                />
                <View style={styles.entryInfo}>
                  <View style={styles.nameRow}>
                    <Text variant="bodyLarge" style={styles.entryName}>
                      {entry.userName}
                    </Text>
                    {isCurrentUser(entry.userId) && (
                      <Chip style={styles.youChip} textStyle={styles.youChipText}>
                        Du
                      </Chip>
                    )}
                  </View>
                  <Text variant="bodySmall" style={styles.entryExercise}>
                    {entry.exerciseName}
                  </Text>
                </View>
              </View>

              <View style={styles.entryRight}>
                <Text variant="titleLarge" style={styles.entryScore}>
                  {entry.score}kg
                </Text>
                <View style={styles.changeContainer}>
                  <MaterialCommunityIcons
                    name={getChangeIcon(entry.change)}
                    size={16}
                    color={getChangeColor(entry.change)}
                  />
                  <Text
                    variant="bodySmall"
                    style={[
                      styles.changeText,
                      { color: getChangeColor(entry.change) },
                    ]}
                  >
                    {entry.change === 0
                      ? '-'
                      : `${Math.abs(entry.change || 0)}`}
                  </Text>
                </View>
              </View>
            </Card.Content>
          </Card>
        ))}
        <View style={styles.bottomSpacing} />
      </ScrollView>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#121212',
  },
  header: {
    padding: 20,
    paddingBottom: 12,
  },
  title: {
    color: '#fff',
    fontWeight: 'bold',
  },
  subtitle: {
    color: '#999',
    marginTop: 4,
  },
  typeSelector: {
    paddingHorizontal: 20,
    marginBottom: 16,
  },
  segmentedButtons: {
    backgroundColor: '#1e1e1e',
  },
  periodSelector: {
    paddingHorizontal: 20,
    marginBottom: 12,
  },
  periodChip: {
    marginRight: 8,
  },
  categorySelector: {
    paddingHorizontal: 20,
    marginBottom: 20,
  },
  categoryChip: {
    marginRight: 8,
  },
  podium: {
    flexDirection: 'row',
    justifyContent: 'center',
    alignItems: 'flex-end',
    paddingHorizontal: 20,
    marginBottom: 20,
    gap: 12,
  },
  podiumPlace: {
    alignItems: 'center',
    flex: 1,
  },
  podiumAvatar: {
    marginTop: 8,
    marginBottom: 8,
  },
  podiumName: {
    color: '#fff',
    textAlign: 'center',
    marginBottom: 4,
  },
  podiumScore: {
    color: '#FF6B35',
    fontWeight: 'bold',
    marginBottom: 8,
  },
  podiumRank: {
    width: '100%',
    backgroundColor: '#1e1e1e',
    borderTopLeftRadius: 12,
    borderTopRightRadius: 12,
    justifyContent: 'center',
    alignItems: 'center',
  },
  rankNumber: {
    color: '#fff',
    fontWeight: 'bold',
  },
  leaderboardList: {
    flex: 1,
    paddingHorizontal: 20,
  },
  listTitle: {
    color: '#fff',
    fontWeight: 'bold',
    marginBottom: 12,
  },
  entryCard: {
    marginBottom: 8,
    backgroundColor: '#1e1e1e',
  },
  currentUserCard: {
    borderWidth: 2,
    borderColor: '#FF6B35',
  },
  entryContent: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
  },
  entryLeft: {
    flexDirection: 'row',
    alignItems: 'center',
    flex: 1,
    gap: 12,
  },
  rankBadge: {
    width: 32,
    height: 32,
    borderRadius: 16,
    justifyContent: 'center',
    alignItems: 'center',
  },
  entryRank: {
    color: '#fff',
    fontWeight: 'bold',
  },
  entryAvatar: {
    backgroundColor: '#FF6B35',
  },
  entryInfo: {
    flex: 1,
  },
  nameRow: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 8,
  },
  entryName: {
    color: '#fff',
    fontWeight: 'bold',
  },
  youChip: {
    height: 20,
    backgroundColor: '#FF6B35',
  },
  youChipText: {
    fontSize: 10,
    color: '#fff',
    marginVertical: 0,
  },
  entryExercise: {
    color: '#999',
    marginTop: 2,
  },
  entryRight: {
    alignItems: 'flex-end',
  },
  entryScore: {
    color: '#fff',
    fontWeight: 'bold',
  },
  changeContainer: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 4,
    marginTop: 4,
  },
  changeText: {
    fontSize: 12,
  },
  bottomSpacing: {
    height: 20,
  },
});

export default LeaderboardScreen;
