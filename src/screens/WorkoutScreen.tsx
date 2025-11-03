import React, { useState } from 'react';
import {
  View,
  StyleSheet,
  ScrollView,
  Modal,
  TouchableOpacity,
} from 'react-native';
import {
  Text,
  Button,
  Card,
  Surface,
  TextInput,
  Chip,
  FAB,
  IconButton,
  Portal,
} from 'react-native-paper';
import { MaterialCommunityIcons } from '@expo/vector-icons';
import { useWorkout } from '../contexts/WorkoutContext';
import { Exercise, ExerciseCategory, Set } from '../types';

const WorkoutScreen = () => {
  const {
    currentWorkout,
    startWorkout,
    addExercise,
    updateExercise,
    completeWorkout,
    cancelWorkout,
  } = useWorkout();

  const [showExerciseModal, setShowExerciseModal] = useState(false);
  const [selectedCategory, setSelectedCategory] = useState<ExerciseCategory>(
    ExerciseCategory.CHEST
  );
  const [exerciseName, setExerciseName] = useState('');
  const [sets, setSets] = useState<Set[]>([]);

  const exercisesByCategory: Record<ExerciseCategory, string[]> = {
    [ExerciseCategory.CHEST]: ['Bankdrücken', 'Schrägbankdrücken', 'Fliegende', 'Dips'],
    [ExerciseCategory.BACK]: ['Klimmzüge', 'Rudern', 'Latziehen', 'Kreuzheben'],
    [ExerciseCategory.LEGS]: ['Kniebeugen', 'Beinpresse', 'Beinstrecker', 'Beinbeuger'],
    [ExerciseCategory.SHOULDERS]: ['Schulterdrücken', 'Seitheben', 'Frontheben', 'Facepulls'],
    [ExerciseCategory.ARMS]: ['Bizeps Curls', 'Trizeps Dips', 'Hammer Curls', 'French Press'],
    [ExerciseCategory.CORE]: ['Crunches', 'Planks', 'Russian Twists', 'Beinheben'],
    [ExerciseCategory.CARDIO]: ['Laufband', 'Rudergerät', 'Fahrrad', 'Crosstrainer'],
  };

  const handleStartWorkout = () => {
    startWorkout();
  };

  const handleAddExercise = () => {
    setShowExerciseModal(true);
    setSets([{ id: '1', reps: 0, weight: 0, completed: false }]);
  };

  const handleSaveExercise = () => {
    if (!exerciseName || sets.length === 0) return;

    const newExercise: Exercise = {
      id: Date.now().toString(),
      name: exerciseName,
      category: selectedCategory,
      sets: sets,
    };

    addExercise(newExercise);
    setShowExerciseModal(false);
    setExerciseName('');
    setSets([]);
  };

  const handleAddSet = () => {
    setSets([...sets, { id: Date.now().toString(), reps: 0, weight: 0, completed: false }]);
  };

  const handleUpdateSet = (setId: string, field: 'reps' | 'weight', value: number) => {
    setSets(
      sets.map((set) => (set.id === setId ? { ...set, [field]: value } : set))
    );
  };

  const handleToggleSetComplete = (exerciseId: string, setId: string) => {
    const exercise = currentWorkout?.exercises.find((ex) => ex.id === exerciseId);
    if (!exercise) return;

    const updatedSets = exercise.sets.map((set) =>
      set.id === setId ? { ...set, completed: !set.completed } : set
    );

    updateExercise(exerciseId, { ...exercise, sets: updatedSets });
  };

  const handleCompleteWorkout = async () => {
    await completeWorkout();
  };

  const getCategoryIcon = (category: ExerciseCategory): string => {
    const icons: Record<ExerciseCategory, string> = {
      [ExerciseCategory.CHEST]: 'weight-lifter',
      [ExerciseCategory.BACK]: 'arrow-up-bold',
      [ExerciseCategory.LEGS]: 'run',
      [ExerciseCategory.SHOULDERS]: 'arm-flex',
      [ExerciseCategory.ARMS]: 'arm-flex-outline',
      [ExerciseCategory.CORE]: 'star',
      [ExerciseCategory.CARDIO]: 'heart-pulse',
    };
    return icons[category];
  };

  if (!currentWorkout) {
    return (
      <View style={styles.emptyContainer}>
        <MaterialCommunityIcons name="dumbbell" size={100} color="#FF6B35" />
        <Text variant="headlineMedium" style={styles.emptyTitle}>
          Bereit für ein Workout?
        </Text>
        <Text variant="bodyLarge" style={styles.emptyText}>
          Starte jetzt und tracke deinen Fortschritt!
        </Text>
        <Button
          mode="contained"
          onPress={handleStartWorkout}
          icon="play"
          style={styles.startButton}
          buttonColor="#FF6B35"
          contentStyle={styles.buttonContent}
        >
          Workout starten
        </Button>

        <View style={styles.tipsContainer}>
          <Text variant="titleMedium" style={styles.tipsTitle}>
            Workout-Tipps 💡
          </Text>
          <Card style={styles.tipCard} mode="elevated">
            <Card.Content>
              <Text variant="bodyMedium" style={styles.tipText}>
                • Tracke jede Übung und jeden Satz
              </Text>
              <Text variant="bodyMedium" style={styles.tipText}>
                • Teile deine Erfolge mit der Community
              </Text>
              <Text variant="bodyMedium" style={styles.tipText}>
                • Sammle Badges für deine Leistungen
              </Text>
            </Card.Content>
          </Card>
        </View>
      </View>
    );
  }

  return (
    <View style={styles.container}>
      <View style={styles.header}>
        <View style={styles.headerContent}>
          <MaterialCommunityIcons name="fire" size={24} color="#FF5722" />
          <Text variant="titleLarge" style={styles.headerTitle}>
            Aktives Workout
          </Text>
        </View>
        <IconButton
          icon="close"
          iconColor="#fff"
          size={24}
          onPress={cancelWorkout}
        />
      </View>

      <ScrollView style={styles.exercisesList}>
        {currentWorkout.exercises.length === 0 ? (
          <View style={styles.noExercises}>
            <MaterialCommunityIcons
              name="clipboard-text-outline"
              size={60}
              color="#666"
            />
            <Text variant="bodyLarge" style={styles.noExercisesText}>
              Noch keine Übungen hinzugefügt
            </Text>
          </View>
        ) : (
          currentWorkout.exercises.map((exercise) => (
            <Card key={exercise.id} style={styles.exerciseCard} mode="elevated">
              <Card.Content>
                <View style={styles.exerciseHeader}>
                  <View style={styles.exerciseTitleContainer}>
                    <MaterialCommunityIcons
                      name={getCategoryIcon(exercise.category) as any}
                      size={24}
                      color="#FF6B35"
                    />
                    <Text variant="titleMedium" style={styles.exerciseName}>
                      {exercise.name}
                    </Text>
                  </View>
                  <Chip
                    style={styles.categoryChip}
                    textStyle={styles.categoryChipText}
                  >
                    {exercise.category}
                  </Chip>
                </View>

                {exercise.sets.map((set, index) => (
                  <View key={set.id} style={styles.setRow}>
                    <Text variant="bodyMedium" style={styles.setNumber}>
                      Satz {index + 1}
                    </Text>
                    <View style={styles.setDetails}>
                      <Text style={styles.setInfo}>
                        {set.weight}kg × {set.reps}
                      </Text>
                      <IconButton
                        icon={set.completed ? 'check-circle' : 'circle-outline'}
                        iconColor={set.completed ? '#4CAF50' : '#666'}
                        size={24}
                        onPress={() => handleToggleSetComplete(exercise.id, set.id)}
                      />
                    </View>
                  </View>
                ))}
              </Card.Content>
            </Card>
          ))
        )}
      </ScrollView>

      <View style={styles.footer}>
        <Button
          mode="outlined"
          onPress={handleAddExercise}
          icon="plus"
          style={styles.addButton}
          textColor="#FF6B35"
        >
          Übung hinzufügen
        </Button>
        <Button
          mode="contained"
          onPress={handleCompleteWorkout}
          icon="check"
          style={styles.completeButton}
          buttonColor="#4CAF50"
          disabled={currentWorkout.exercises.length === 0}
        >
          Workout beenden
        </Button>
      </View>

      {/* Add Exercise Modal */}
      <Portal>
        <Modal
          visible={showExerciseModal}
          onRequestClose={() => setShowExerciseModal(false)}
          transparent
          animationType="slide"
        >
          <View style={styles.modalContainer}>
            <Surface style={styles.modalContent} elevation={4}>
              <View style={styles.modalHeader}>
                <Text variant="titleLarge" style={styles.modalTitle}>
                  Übung hinzufügen
                </Text>
                <IconButton
                  icon="close"
                  onPress={() => setShowExerciseModal(false)}
                />
              </View>

              <ScrollView style={styles.modalBody}>
                <Text variant="titleSmall" style={styles.sectionLabel}>
                  Kategorie
                </Text>
                <ScrollView
                  horizontal
                  showsHorizontalScrollIndicator={false}
                  style={styles.categoriesScroll}
                >
                  {Object.values(ExerciseCategory).map((category) => (
                    <Chip
                      key={category}
                      selected={selectedCategory === category}
                      onPress={() => setSelectedCategory(category)}
                      style={styles.categoryChipModal}
                      selectedColor="#FF6B35"
                    >
                      {category}
                    </Chip>
                  ))}
                </ScrollView>

                <Text variant="titleSmall" style={styles.sectionLabel}>
                  Übung auswählen
                </Text>
                <ScrollView
                  horizontal
                  showsHorizontalScrollIndicator={false}
                  style={styles.exercisesScroll}
                >
                  {exercisesByCategory[selectedCategory].map((name) => (
                    <Chip
                      key={name}
                      selected={exerciseName === name}
                      onPress={() => setExerciseName(name)}
                      style={styles.exerciseChip}
                      selectedColor="#FF6B35"
                    >
                      {name}
                    </Chip>
                  ))}
                </ScrollView>

                <TextInput
                  label="Oder eigene Übung eingeben"
                  value={exerciseName}
                  onChangeText={setExerciseName}
                  mode="outlined"
                  style={styles.input}
                  theme={{ colors: { primary: '#FF6B35' } }}
                />

                <Text variant="titleSmall" style={styles.sectionLabel}>
                  Sätze
                </Text>
                {sets.map((set, index) => (
                  <View key={set.id} style={styles.setInputRow}>
                    <Text style={styles.setLabel}>Satz {index + 1}</Text>
                    <TextInput
                      label="Gewicht (kg)"
                      value={set.weight?.toString() || ''}
                      onChangeText={(text) =>
                        handleUpdateSet(set.id, 'weight', parseInt(text) || 0)
                      }
                      keyboardType="numeric"
                      mode="outlined"
                      style={styles.setInput}
                      theme={{ colors: { primary: '#FF6B35' } }}
                    />
                    <TextInput
                      label="Wiederholungen"
                      value={set.reps?.toString() || ''}
                      onChangeText={(text) =>
                        handleUpdateSet(set.id, 'reps', parseInt(text) || 0)
                      }
                      keyboardType="numeric"
                      mode="outlined"
                      style={styles.setInput}
                      theme={{ colors: { primary: '#FF6B35' } }}
                    />
                  </View>
                ))}

                <Button
                  mode="outlined"
                  onPress={handleAddSet}
                  icon="plus"
                  style={styles.addSetButton}
                  textColor="#FF6B35"
                >
                  Satz hinzufügen
                </Button>
              </ScrollView>

              <View style={styles.modalFooter}>
                <Button
                  mode="contained"
                  onPress={handleSaveExercise}
                  disabled={!exerciseName || sets.length === 0}
                  buttonColor="#FF6B35"
                >
                  Übung speichern
                </Button>
              </View>
            </Surface>
          </View>
        </Modal>
      </Portal>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#121212',
  },
  emptyContainer: {
    flex: 1,
    backgroundColor: '#121212',
    justifyContent: 'center',
    alignItems: 'center',
    padding: 20,
  },
  emptyTitle: {
    color: '#fff',
    marginTop: 20,
    fontWeight: 'bold',
  },
  emptyText: {
    color: '#999',
    textAlign: 'center',
    marginTop: 12,
    marginBottom: 32,
  },
  startButton: {
    marginBottom: 40,
  },
  buttonContent: {
    paddingVertical: 8,
    paddingHorizontal: 16,
  },
  tipsContainer: {
    width: '100%',
    marginTop: 20,
  },
  tipsTitle: {
    color: '#fff',
    marginBottom: 12,
    fontWeight: 'bold',
  },
  tipCard: {
    backgroundColor: '#1e1e1e',
  },
  tipText: {
    color: '#999',
    marginVertical: 4,
  },
  header: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    padding: 16,
    backgroundColor: '#1e1e1e',
  },
  headerContent: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 12,
  },
  headerTitle: {
    color: '#fff',
    fontWeight: 'bold',
  },
  exercisesList: {
    flex: 1,
    padding: 16,
  },
  noExercises: {
    alignItems: 'center',
    marginTop: 60,
  },
  noExercisesText: {
    color: '#666',
    marginTop: 16,
  },
  exerciseCard: {
    marginBottom: 16,
    backgroundColor: '#1e1e1e',
  },
  exerciseHeader: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: 16,
  },
  exerciseTitleContainer: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 12,
  },
  exerciseName: {
    color: '#fff',
    fontWeight: 'bold',
  },
  categoryChip: {
    backgroundColor: '#2a2a2a',
  },
  categoryChipText: {
    fontSize: 10,
  },
  setRow: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    paddingVertical: 8,
    borderTopWidth: 1,
    borderTopColor: '#333',
  },
  setNumber: {
    color: '#999',
  },
  setDetails: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 16,
  },
  setInfo: {
    color: '#fff',
    fontSize: 16,
  },
  footer: {
    padding: 16,
    backgroundColor: '#1e1e1e',
    gap: 12,
  },
  addButton: {
    borderColor: '#FF6B35',
  },
  completeButton: {},
  modalContainer: {
    flex: 1,
    backgroundColor: 'rgba(0, 0, 0, 0.7)',
    justifyContent: 'flex-end',
  },
  modalContent: {
    backgroundColor: '#1e1e1e',
    borderTopLeftRadius: 20,
    borderTopRightRadius: 20,
    maxHeight: '90%',
  },
  modalHeader: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    padding: 16,
    borderBottomWidth: 1,
    borderBottomColor: '#333',
  },
  modalTitle: {
    color: '#fff',
    fontWeight: 'bold',
  },
  modalBody: {
    padding: 16,
  },
  sectionLabel: {
    color: '#fff',
    marginTop: 16,
    marginBottom: 8,
  },
  categoriesScroll: {
    marginBottom: 8,
  },
  categoryChipModal: {
    marginRight: 8,
  },
  exercisesScroll: {
    marginBottom: 16,
  },
  exerciseChip: {
    marginRight: 8,
  },
  input: {
    marginBottom: 16,
    backgroundColor: '#2a2a2a',
  },
  setInputRow: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 12,
    marginBottom: 12,
  },
  setLabel: {
    color: '#999',
    width: 60,
  },
  setInput: {
    flex: 1,
    backgroundColor: '#2a2a2a',
  },
  addSetButton: {
    marginTop: 8,
    marginBottom: 16,
    borderColor: '#FF6B35',
  },
  modalFooter: {
    padding: 16,
    borderTopWidth: 1,
    borderTopColor: '#333',
  },
});

export default WorkoutScreen;
