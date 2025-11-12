from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Count, Sum, Avg, Q
from django.contrib.auth.models import User
from .models import Category, Post, Comment
from .serializers import (
    UserSerializer, CategorySerializer,
    PostListSerializer, PostDetailSerializer,
    CommentSerializer,
    BlogStatisticsSerializer, CategoryStatisticsSerializer
)

# ———————— READ-ONLY Endpoints ————————

class PostListView(generics.ListAPIView):
    queryset = Post.objects.filter(status='published').select_related('author', 'category')
    serializer_class = PostListSerializer


class PostDetailView(generics.RetrieveAPIView):
    queryset = Post.objects.filter(status='published').select_related('author', 'category')
    serializer_class = PostDetailSerializer

    def get_object(self):
        obj = super().get_object()
        obj.views_count += 1
        obj.save(update_fields=['views_count'])
        return obj


class PostCommentsView(generics.ListAPIView):
    serializer_class = CommentSerializer

    def get_queryset(self):
        post_pk = self.kwargs['pk']
        return Comment.objects.filter(
            post_id=post_pk,
            is_approved=True,
            parent__isnull=True  
        ).select_related('author').prefetch_related(
            'replies__author' 
        )


class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class CategoryPostsView(generics.ListAPIView):
    serializer_class = PostListSerializer

    def get_queryset(self):
        category_pk = self.kwargs['pk']
        return Post.objects.filter(
            category_id=category_pk,
            status='published'
        ).select_related('author', 'category')


class AuthorListView(generics.ListAPIView):
    queryset = User.objects.annotate(
        posts_count=Count('posts', filter=Q(posts__status='published'))
    )
    serializer_class = UserSerializer


class AuthorPostsView(generics.ListAPIView):
    serializer_class = PostListSerializer

    def get_queryset(self):
        author_pk = self.kwargs['pk']
        return Post.objects.filter(
            author_id=author_pk,
            status='published'
        ).select_related('author', 'category')


class MyPostsView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = PostListSerializer

    def get_queryset(self):
        return Post.objects.filter(
            author=self.request.user
        ).select_related('author', 'category')


class PopularPostsView(generics.ListAPIView):
    serializer_class = PostListSerializer

    def get_queryset(self):
        return Post.objects.filter(status='published').order_by('-views_count')[:5]


class BlogStatisticsView(APIView):
    def get(self, request):

        total_posts = Post.objects.count()
        published_posts = Post.objects.filter(status='published').count()
        draft_posts = total_posts - published_posts
        total_comments = Comment.objects.filter(is_approved=True).count()
        total_views = Post.objects.aggregate(total=Sum('views_count'))['total'] or 0


        top_posts = Post.objects.filter(status='published').order_by('-views_count')[:5]

        top_authors = User.objects.annotate(
            posts_count=Count('posts', filter=Q(posts__status='published'))
        ).order_by('-posts_count')[:3]

        data = {
            'total_posts': total_posts,
            'published_posts': published_posts,
            'draft_posts': draft_posts,
            'total_comments': total_comments,
            'total_views': total_views,
            'top_posts': top_posts,
            'top_authors': top_authors,
        }

        serializer = BlogStatisticsSerializer(data)
        return Response(serializer.data)