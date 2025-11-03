import React, { useState, useEffect } from 'react';
import {
  View,
  StyleSheet,
  ScrollView,
  TouchableOpacity,
  RefreshControl,
} from 'react-native';
import {
  Text,
  Card,
  Avatar,
  IconButton,
  Button,
  TextInput,
  Chip,
  Divider,
} from 'react-native-paper';
import { MaterialCommunityIcons } from '@expo/vector-icons';
import { FeedPost, FeedPostType, Comment } from '../types';
import { useAuth } from '../contexts/AuthContext';

const FeedScreen = () => {
  const { user } = useAuth();
  const [refreshing, setRefreshing] = useState(false);
  const [posts, setPosts] = useState<FeedPost[]>([]);

  useEffect(() => {
    loadFeed();
  }, []);

  const loadFeed = () => {
    // Mock data - In production, fetch from API
    const mockPosts: FeedPost[] = [
      {
        id: '1',
        userId: '2',
        userName: 'Sarah Strong',
        userAvatar: undefined,
        type: FeedPostType.PERSONAL_BEST,
        content: 'Neuer persönlicher Rekord beim Bankdrücken! 💪',
        workout: undefined,
        badge: undefined,
        likes: ['1', '3', '4'],
        comments: [
          {
            id: '1',
            userId: '1',
            userName: 'Max Power',
            text: 'Krass! Gut gemacht! 🔥',
            createdAt: new Date(),
          },
        ],
        createdAt: new Date(Date.now() - 3600000),
      },
      {
        id: '2',
        userId: '3',
        userName: 'Tom Trainer',
        userAvatar: undefined,
        type: FeedPostType.WORKOUT,
        content: 'Intensives Beintraining heute abgeschlossen! 8 Übungen, 60 Minuten pure Power 🦵',
        workout: undefined,
        likes: ['1', '2'],
        comments: [],
        createdAt: new Date(Date.now() - 7200000),
      },
      {
        id: '3',
        userId: '5',
        userName: 'Lisa Lift',
        userAvatar: undefined,
        type: FeedPostType.BADGE,
        content: 'Neues Badge freigeschaltet! 7-Tage-Streak 🏆',
        badge: {
          id: '1',
          name: '7-Tage-Streak',
          description: '7 Tage in Folge trainiert',
          icon: 'fire',
          rarity: 'RARE' as any,
        },
        likes: ['1', '2', '4'],
        comments: [
          {
            id: '2',
            userId: '2',
            userName: 'Sarah Strong',
            text: 'Weiter so! 💪',
            createdAt: new Date(),
          },
        ],
        createdAt: new Date(Date.now() - 10800000),
      },
    ];

    setPosts(mockPosts);
  };

  const onRefresh = async () => {
    setRefreshing(true);
    await new Promise((resolve) => setTimeout(resolve, 1000));
    loadFeed();
    setRefreshing(false);
  };

  const handleLike = (postId: string) => {
    setPosts(
      posts.map((post) => {
        if (post.id === postId) {
          const isLiked = post.likes.includes(user?.id || '');
          return {
            ...post,
            likes: isLiked
              ? post.likes.filter((id) => id !== user?.id)
              : [...post.likes, user?.id || ''],
          };
        }
        return post;
      })
    );
  };

  const getPostIcon = (type: FeedPostType) => {
    switch (type) {
      case FeedPostType.WORKOUT:
        return 'dumbbell';
      case FeedPostType.PERSONAL_BEST:
        return 'trending-up';
      case FeedPostType.BADGE:
        return 'trophy';
      case FeedPostType.ACHIEVEMENT:
        return 'star';
      case FeedPostType.MOTIVATION:
        return 'fire';
      default:
        return 'information';
    }
  };

  const getPostColor = (type: FeedPostType) => {
    switch (type) {
      case FeedPostType.WORKOUT:
        return '#FF6B35';
      case FeedPostType.PERSONAL_BEST:
        return '#4CAF50';
      case FeedPostType.BADGE:
        return '#FFD700';
      case FeedPostType.ACHIEVEMENT:
        return '#9C27B0';
      case FeedPostType.MOTIVATION:
        return '#FF5722';
      default:
        return '#666';
    }
  };

  const formatTime = (date: Date) => {
    const now = new Date();
    const diff = Math.floor((now.getTime() - date.getTime()) / 1000);

    if (diff < 60) return 'Gerade eben';
    if (diff < 3600) return `vor ${Math.floor(diff / 60)}min`;
    if (diff < 86400) return `vor ${Math.floor(diff / 3600)}h`;
    return `vor ${Math.floor(diff / 86400)}d`;
  };

  return (
    <View style={styles.container}>
      {/* Header */}
      <View style={styles.header}>
        <Text variant="headlineMedium" style={styles.title}>
          Community Feed 📰
        </Text>
        <IconButton
          icon="plus-circle"
          iconColor="#FF6B35"
          size={28}
          onPress={() => {}}
        />
      </View>

      {/* Filter Chips */}
      <ScrollView
        horizontal
        showsHorizontalScrollIndicator={false}
        style={styles.filterContainer}
      >
        <Chip
          selected
          onPress={() => {}}
          style={styles.filterChip}
          selectedColor="#FF6B35"
        >
          Alle
        </Chip>
        <Chip onPress={() => {}} style={styles.filterChip}>
          Workouts
        </Chip>
        <Chip onPress={() => {}} style={styles.filterChip}>
          Rekorde
        </Chip>
        <Chip onPress={() => {}} style={styles.filterChip}>
          Badges
        </Chip>
        <Chip onPress={() => {}} style={styles.filterChip}>
          Freunde
        </Chip>
      </ScrollView>

      {/* Feed */}
      <ScrollView
        style={styles.feed}
        refreshControl={
          <RefreshControl
            refreshing={refreshing}
            onRefresh={onRefresh}
            tintColor="#FF6B35"
          />
        }
      >
        {posts.map((post) => (
          <Card key={post.id} style={styles.postCard} mode="elevated">
            <Card.Content>
              {/* Post Header */}
              <View style={styles.postHeader}>
                <View style={styles.postUserInfo}>
                  <Avatar.Text
                    size={40}
                    label={post.userName.substring(0, 2).toUpperCase()}
                    style={styles.postAvatar}
                  />
                  <View style={styles.postUserDetails}>
                    <Text variant="bodyLarge" style={styles.postUserName}>
                      {post.userName}
                    </Text>
                    <View style={styles.postMeta}>
                      <MaterialCommunityIcons
                        name={getPostIcon(post.type)}
                        size={14}
                        color={getPostColor(post.type)}
                      />
                      <Text variant="bodySmall" style={styles.postTime}>
                        {formatTime(post.createdAt)}
                      </Text>
                    </View>
                  </View>
                </View>
                <IconButton
                  icon="dots-vertical"
                  iconColor="#999"
                  size={20}
                  onPress={() => {}}
                />
              </View>

              {/* Post Content */}
              <Text variant="bodyLarge" style={styles.postContent}>
                {post.content}
              </Text>

              {/* Badge Display */}
              {post.badge && (
                <View style={styles.badgeDisplay}>
                  <View style={styles.badgeIcon}>
                    <MaterialCommunityIcons
                      name={post.badge.icon as any}
                      size={40}
                      color="#FFD700"
                    />
                  </View>
                  <View style={styles.badgeInfo}>
                    <Text variant="titleMedium" style={styles.badgeName}>
                      {post.badge.name}
                    </Text>
                    <Text variant="bodySmall" style={styles.badgeDescription}>
                      {post.badge.description}
                    </Text>
                  </View>
                </View>
              )}

              {/* Post Actions */}
              <View style={styles.postActions}>
                <TouchableOpacity
                  style={styles.actionButton}
                  onPress={() => handleLike(post.id)}
                >
                  <MaterialCommunityIcons
                    name={
                      post.likes.includes(user?.id || '')
                        ? 'heart'
                        : 'heart-outline'
                    }
                    size={24}
                    color={
                      post.likes.includes(user?.id || '') ? '#F44336' : '#999'
                    }
                  />
                  <Text
                    variant="bodyMedium"
                    style={[
                      styles.actionText,
                      post.likes.includes(user?.id || '') && styles.activeActionText,
                    ]}
                  >
                    {post.likes.length}
                  </Text>
                </TouchableOpacity>

                <TouchableOpacity style={styles.actionButton}>
                  <MaterialCommunityIcons
                    name="comment-outline"
                    size={24}
                    color="#999"
                  />
                  <Text variant="bodyMedium" style={styles.actionText}>
                    {post.comments.length}
                  </Text>
                </TouchableOpacity>

                <TouchableOpacity style={styles.actionButton}>
                  <MaterialCommunityIcons
                    name="share-variant"
                    size={24}
                    color="#999"
                  />
                </TouchableOpacity>
              </View>

              {/* Comments */}
              {post.comments.length > 0 && (
                <>
                  <Divider style={styles.divider} />
                  <View style={styles.commentsSection}>
                    {post.comments.map((comment) => (
                      <View key={comment.id} style={styles.comment}>
                        <Avatar.Text
                          size={30}
                          label={comment.userName.substring(0, 2).toUpperCase()}
                          style={styles.commentAvatar}
                        />
                        <View style={styles.commentContent}>
                          <Text variant="bodyMedium" style={styles.commentUserName}>
                            {comment.userName}
                          </Text>
                          <Text variant="bodyMedium" style={styles.commentText}>
                            {comment.text}
                          </Text>
                        </View>
                      </View>
                    ))}
                  </View>
                </>
              )}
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
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    paddingHorizontal: 20,
    paddingTop: 10,
    paddingBottom: 10,
  },
  title: {
    color: '#fff',
    fontWeight: 'bold',
  },
  filterContainer: {
    paddingHorizontal: 20,
    marginBottom: 16,
  },
  filterChip: {
    marginRight: 8,
  },
  feed: {
    flex: 1,
    paddingHorizontal: 20,
  },
  postCard: {
    marginBottom: 16,
    backgroundColor: '#1e1e1e',
  },
  postHeader: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'flex-start',
    marginBottom: 12,
  },
  postUserInfo: {
    flexDirection: 'row',
    alignItems: 'center',
    flex: 1,
  },
  postAvatar: {
    backgroundColor: '#FF6B35',
  },
  postUserDetails: {
    marginLeft: 12,
    flex: 1,
  },
  postUserName: {
    color: '#fff',
    fontWeight: 'bold',
  },
  postMeta: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 6,
    marginTop: 2,
  },
  postTime: {
    color: '#999',
  },
  postContent: {
    color: '#fff',
    marginBottom: 12,
    lineHeight: 22,
  },
  badgeDisplay: {
    flexDirection: 'row',
    alignItems: 'center',
    backgroundColor: '#2a2a2a',
    padding: 16,
    borderRadius: 12,
    marginBottom: 12,
    gap: 16,
  },
  badgeIcon: {
    width: 60,
    height: 60,
    borderRadius: 30,
    backgroundColor: '#333',
    justifyContent: 'center',
    alignItems: 'center',
  },
  badgeInfo: {
    flex: 1,
  },
  badgeName: {
    color: '#fff',
    fontWeight: 'bold',
  },
  badgeDescription: {
    color: '#999',
    marginTop: 4,
  },
  postActions: {
    flexDirection: 'row',
    gap: 24,
    paddingVertical: 8,
  },
  actionButton: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 6,
  },
  actionText: {
    color: '#999',
  },
  activeActionText: {
    color: '#F44336',
  },
  divider: {
    backgroundColor: '#333',
    marginVertical: 12,
  },
  commentsSection: {
    gap: 12,
  },
  comment: {
    flexDirection: 'row',
    gap: 12,
  },
  commentAvatar: {
    backgroundColor: '#2196F3',
  },
  commentContent: {
    flex: 1,
    backgroundColor: '#2a2a2a',
    padding: 12,
    borderRadius: 12,
  },
  commentUserName: {
    color: '#fff',
    fontWeight: 'bold',
    marginBottom: 4,
  },
  commentText: {
    color: '#fff',
  },
  bottomSpacing: {
    height: 20,
  },
});

export default FeedScreen;
