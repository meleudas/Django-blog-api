# blog/serializers.py
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Category, Post, Comment

class UserSerializer(serializers.ModelSerializer):
    posts_count = serializers.SerializerMethodField()
    full_name = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'full_name', 'posts_count']

    def get_posts_count(self, obj):
        return getattr(obj, 'posts_count', obj.posts.filter(status='published').count())

    def get_full_name(self, obj):
        return obj.get_full_name() or obj.username


class CategorySerializer(serializers.ModelSerializer):
    posts_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'posts_count']


class CommentSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)
    replies = serializers.SerializerMethodField()

    class Meta:
        model = Comment
        fields = ['id', 'post', 'author', 'content', 'parent', 'is_approved', 'created_at', 'updated_at', 'replies']

    def get_replies(self, obj):
        # Повертаємо лише схвалені відповіді
        if hasattr(obj, 'replies'):
            replies = obj.replies.filter(is_approved=True)
        else:
            replies = obj.comment_set.filter(is_approved=True)  
        return CommentSerializer(replies, many=True, context=self.context).data


class PostListSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    reading_time = serializers.IntegerField(read_only=True)
    comments_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Post
        fields = [
            'id', 'title', 'slug', 'author', 'category',
            'excerpt', 'featured_image', 'status',
            'views_count', 'created_at', 'updated_at', 'published_at',
            'reading_time', 'comments_count'
        ]


class PostDetailSerializer(PostListSerializer):
    content = serializers.CharField()  

    class Meta(PostListSerializer.Meta):
        fields = PostListSerializer.Meta.fields + ['content']


# Статистика
class BlogStatisticsSerializer(serializers.Serializer):
    total_posts = serializers.IntegerField()
    published_posts = serializers.IntegerField()
    draft_posts = serializers.IntegerField()
    total_comments = serializers.IntegerField()
    total_views = serializers.IntegerField()
    top_posts = PostListSerializer(many=True)
    top_authors = UserSerializer(many=True)


class CategoryStatisticsSerializer(serializers.Serializer):
    category = serializers.CharField()
    posts_count = serializers.IntegerField()
    total_views = serializers.IntegerField()
    avg_comments_per_post = serializers.FloatField()