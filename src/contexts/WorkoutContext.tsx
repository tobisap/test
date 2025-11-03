import React, { createContext, useContext, useState, ReactNode } from 'react';
import AsyncStorage from '@react-native-async-storage/async-storage';
import { Workout, Exercise, UserStats, PersonalBest } from '../types';
import { useAuth } from './AuthContext';

interface WorkoutContextType {
  currentWorkout: Workout | null;
  workoutHistory: Workout[];
  userStats: UserStats | null;
  startWorkout: () => void;
  addExercise: (exercise: Exercise) => void;
  updateExercise: (exerciseId: string, exercise: Exercise) => void;
  completeWorkout: () => Promise<void>;
  cancelWorkout: () => void;
  loadWorkoutHistory: () => Promise<void>;
  loadUserStats: () => Promise<void>;
}

const WorkoutContext = createContext<WorkoutContextType | undefined>(undefined);

export const useWorkout = () => {
  const context = useContext(WorkoutContext);
  if (!context) {
    throw new Error('useWorkout must be used within WorkoutProvider');
  }
  return context;
};

interface WorkoutProviderProps {
  children: ReactNode;
}

export const WorkoutProvider: React.FC<WorkoutProviderProps> = ({ children }) => {
  const { user } = useAuth();
  const [currentWorkout, setCurrentWorkout] = useState<Workout | null>(null);
  const [workoutHistory, setWorkoutHistory] = useState<Workout[]>([]);
  const [userStats, setUserStats] = useState<UserStats | null>(null);

  const startWorkout = () => {
    if (!user) return;

    const newWorkout: Workout = {
      id: Date.now().toString(),
      userId: user.id,
      userName: user.displayName,
      userAvatar: user.avatar,
      exercises: [],
      duration: 0,
      totalWeight: 0,
      date: new Date(),
      isPublic: true,
      likes: [],
      comments: [],
    };

    setCurrentWorkout(newWorkout);
  };

  const addExercise = (exercise: Exercise) => {
    if (!currentWorkout) return;

    setCurrentWorkout({
      ...currentWorkout,
      exercises: [...currentWorkout.exercises, exercise],
    });
  };

  const updateExercise = (exerciseId: string, exercise: Exercise) => {
    if (!currentWorkout) return;

    setCurrentWorkout({
      ...currentWorkout,
      exercises: currentWorkout.exercises.map((ex) =>
        ex.id === exerciseId ? exercise : ex
      ),
    });
  };

  const completeWorkout = async () => {
    if (!currentWorkout || !user) return;

    try {
      // Calculate total weight
      const totalWeight = currentWorkout.exercises.reduce((total, exercise) => {
        const exerciseWeight = exercise.sets.reduce(
          (sum, set) => sum + (set.completed ? set.weight * set.reps : 0),
          0
        );
        return total + exerciseWeight;
      }, 0);

      const completedWorkout = {
        ...currentWorkout,
        totalWeight,
      };

      // Save to history
      const history = [...workoutHistory, completedWorkout];
      setWorkoutHistory(history);
      await AsyncStorage.setItem(
        `@workouts_${user.id}`,
        JSON.stringify(history)
      );

      // Update user stats
      await updateStats(completedWorkout);

      // Clear current workout
      setCurrentWorkout(null);
    } catch (error) {
      console.error('Error completing workout:', error);
    }
  };

  const cancelWorkout = () => {
    setCurrentWorkout(null);
  };

  const loadWorkoutHistory = async () => {
    if (!user) return;

    try {
      const data = await AsyncStorage.getItem(`@workouts_${user.id}`);
      if (data) {
        setWorkoutHistory(JSON.parse(data));
      }
    } catch (error) {
      console.error('Error loading workout history:', error);
    }
  };

  const updateStats = async (workout: Workout) => {
    if (!user) return;

    try {
      const currentStats = userStats || {
        userId: user.id,
        totalWorkouts: 0,
        totalWeight: 0,
        totalReps: 0,
        currentStreak: 0,
        longestStreak: 0,
        personalBests: [],
        weeklyStats: {
          week: new Date().getWeek(),
          year: new Date().getFullYear(),
          workouts: 0,
          totalWeight: 0,
          totalReps: 0,
        },
      };

      const totalReps = workout.exercises.reduce((total, exercise) => {
        return total + exercise.sets.reduce((sum, set) => sum + (set.completed ? set.reps : 0), 0);
      }, 0);

      const updatedStats: UserStats = {
        ...currentStats,
        totalWorkouts: currentStats.totalWorkouts + 1,
        totalWeight: currentStats.totalWeight + workout.totalWeight,
        totalReps: currentStats.totalReps + totalReps,
      };

      setUserStats(updatedStats);
      await AsyncStorage.setItem(
        `@stats_${user.id}`,
        JSON.stringify(updatedStats)
      );
    } catch (error) {
      console.error('Error updating stats:', error);
    }
  };

  const loadUserStats = async () => {
    if (!user) return;

    try {
      const data = await AsyncStorage.getItem(`@stats_${user.id}`);
      if (data) {
        setUserStats(JSON.parse(data));
      }
    } catch (error) {
      console.error('Error loading stats:', error);
    }
  };

  return (
    <WorkoutContext.Provider
      value={{
        currentWorkout,
        workoutHistory,
        userStats,
        startWorkout,
        addExercise,
        updateExercise,
        completeWorkout,
        cancelWorkout,
        loadWorkoutHistory,
        loadUserStats,
      }}
    >
      {children}
    </WorkoutContext.Provider>
  );
};

// Helper extension for Date
declare global {
  interface Date {
    getWeek(): number;
  }
}

Date.prototype.getWeek = function () {
  const d = new Date(Date.UTC(this.getFullYear(), this.getMonth(), this.getDate()));
  const dayNum = d.getUTCDay() || 7;
  d.setUTCDate(d.getUTCDate() + 4 - dayNum);
  const yearStart = new Date(Date.UTC(d.getUTCFullYear(), 0, 1));
  return Math.ceil((((d.getTime() - yearStart.getTime()) / 86400000) + 1) / 7);
};
