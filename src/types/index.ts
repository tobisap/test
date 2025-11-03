// User Types
export interface User {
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
  createdAt: Date;
}

// Workout Types
export interface Workout {
  id: string;
  userId: string;
  userName: string;
  userAvatar?: string;
  exercises: Exercise[];
  duration: number; // in minutes
  totalWeight: number; // total weight lifted
  date: Date;
  notes?: string;
  isPublic: boolean;
  likes: string[]; // user IDs
  comments: Comment[];
}

export interface Exercise {
  id: string;
  name: string;
  category: ExerciseCategory;
  sets: Set[];
  personalBest?: boolean;
  previousBest?: number;
}

export interface Set {
  id: string;
  reps: number;
  weight: number; // in kg
  completed: boolean;
}

export enum ExerciseCategory {
  CHEST = 'CHEST',
  BACK = 'BACK',
  LEGS = 'LEGS',
  SHOULDERS = 'SHOULDERS',
  ARMS = 'ARMS',
  CORE = 'CORE',
  CARDIO = 'CARDIO',
}

// Leaderboard Types
export interface LeaderboardEntry {
  userId: string;
  userName: string;
  userAvatar?: string;
  score: number;
  rank: number;
  exerciseName: string;
  date: Date;
  change?: number; // rank change from previous period
}

export interface Leaderboard {
  id: string;
  title: string;
  type: LeaderboardType;
  period: LeaderboardPeriod;
  exerciseCategory?: ExerciseCategory;
  entries: LeaderboardEntry[];
  lastUpdated: Date;
}

export enum LeaderboardType {
  LOCAL = 'LOCAL',
  GLOBAL = 'GLOBAL',
  GYM = 'GYM',
}

export enum LeaderboardPeriod {
  DAILY = 'DAILY',
  WEEKLY = 'WEEKLY',
  MONTHLY = 'MONTHLY',
  ALL_TIME = 'ALL_TIME',
}

// Badge Types
export interface Badge {
  id: string;
  name: string;
  description: string;
  icon: string;
  rarity: BadgeRarity;
  unlockedAt?: Date;
  progress?: number;
  maxProgress?: number;
}

export enum BadgeRarity {
  COMMON = 'COMMON',
  RARE = 'RARE',
  EPIC = 'EPIC',
  LEGENDARY = 'LEGENDARY',
}

// Social Feed Types
export interface FeedPost {
  id: string;
  userId: string;
  userName: string;
  userAvatar?: string;
  type: FeedPostType;
  content: string;
  workout?: Workout;
  badge?: Badge;
  image?: string;
  likes: string[]; // user IDs
  comments: Comment[];
  createdAt: Date;
}

export enum FeedPostType {
  WORKOUT = 'WORKOUT',
  PERSONAL_BEST = 'PERSONAL_BEST',
  BADGE = 'BADGE',
  ACHIEVEMENT = 'ACHIEVEMENT',
  MOTIVATION = 'MOTIVATION',
}

export interface Comment {
  id: string;
  userId: string;
  userName: string;
  userAvatar?: string;
  text: string;
  createdAt: Date;
}

// Gym-Mates Types
export interface GymMate {
  id: string;
  username: string;
  displayName: string;
  avatar?: string;
  gymId: string;
  isOnline: boolean;
  lastSeen?: Date;
  isFriend: boolean;
}

export interface SpottingRequest {
  id: string;
  requesterId: string;
  requesterName: string;
  requesterAvatar?: string;
  exercise: string;
  gymId: string;
  location?: string;
  status: SpottingRequestStatus;
  createdAt: Date;
  acceptedBy?: string;
}

export enum SpottingRequestStatus {
  PENDING = 'PENDING',
  ACCEPTED = 'ACCEPTED',
  COMPLETED = 'COMPLETED',
  CANCELLED = 'CANCELLED',
}

// Challenge Types
export interface Challenge {
  id: string;
  title: string;
  description: string;
  type: ChallengeType;
  targetValue: number;
  currentValue: number;
  unit: string;
  startDate: Date;
  endDate: Date;
  participants: ChallengeParticipant[];
  prize?: string;
  isPremium: boolean;
}

export interface ChallengeParticipant {
  userId: string;
  userName: string;
  userAvatar?: string;
  progress: number;
  rank: number;
}

export enum ChallengeType {
  TOTAL_WEIGHT = 'TOTAL_WEIGHT',
  TOTAL_REPS = 'TOTAL_REPS',
  WORKOUT_COUNT = 'WORKOUT_COUNT',
  STREAK = 'STREAK',
  SPECIFIC_EXERCISE = 'SPECIFIC_EXERCISE',
}

// Notification Types
export interface AppNotification {
  id: string;
  userId: string;
  type: NotificationType;
  title: string;
  message: string;
  data?: any;
  read: boolean;
  createdAt: Date;
}

export enum NotificationType {
  WORKOUT_REMINDER = 'WORKOUT_REMINDER',
  FRIEND_REQUEST = 'FRIEND_REQUEST',
  SPOTTING_REQUEST = 'SPOTTING_REQUEST',
  NEW_BADGE = 'NEW_BADGE',
  LEADERBOARD_UPDATE = 'LEADERBOARD_UPDATE',
  CHALLENGE_INVITE = 'CHALLENGE_INVITE',
  COMMENT = 'COMMENT',
  LIKE = 'LIKE',
}

// Stats Types
export interface UserStats {
  userId: string;
  totalWorkouts: number;
  totalWeight: number;
  totalReps: number;
  currentStreak: number;
  longestStreak: number;
  favoriteExercise?: string;
  personalBests: PersonalBest[];
  weeklyStats: WeeklyStats;
}

export interface PersonalBest {
  exerciseName: string;
  category: ExerciseCategory;
  weight: number;
  reps: number;
  date: Date;
}

export interface WeeklyStats {
  week: number;
  year: number;
  workouts: number;
  totalWeight: number;
  totalReps: number;
}

// Navigation Types
export type RootStackParamList = {
  Auth: undefined;
  Main: undefined;
};

export type MainTabParamList = {
  Home: undefined;
  Workout: undefined;
  Feed: undefined;
  Leaderboard: undefined;
  Profile: undefined;
};

export type WorkoutStackParamList = {
  WorkoutHome: undefined;
  StartWorkout: undefined;
  ExerciseDetail: { exerciseId: string };
};
