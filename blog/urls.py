# blog/urls.py
from django.urls import path

from . import views

urlpatterns = [
    path('posts/', views.PostListView.as_view(), name='post-list'),
    path('posts/<int:pk>/', views.PostDetailView.as_view(), name='post-detail'),
    path('posts/<int:pk>/comments/', views.PostCommentsView.as_view(), name='post-comments'),
    path('categories/', views.CategoryListView.as_view(), name='category-list'),
    path('categories/<int:pk>/posts/', views.CategoryPostsView.as_view(), name='category-posts'),
    path('authors/', views.AuthorListView.as_view(), name='author-list'),
    path('authors/<int:pk>/posts/', views.AuthorPostsView.as_view(), name='author-posts'),
    path('my-posts/', views.MyPostsView.as_view(), name='my-posts'),
    path('popular/', views.PopularPostsView.as_view(), name='popular-posts'),
    path('statistics/', views.BlogStatisticsView.as_view(), name='blog-statistics'),
]
