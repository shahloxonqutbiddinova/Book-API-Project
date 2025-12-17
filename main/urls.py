from django.urls import path
from .views import (
    BookListAPIView, BookDetailUpdateDestroyAPIView, ArticleListAPIView,
    ArticleDetailUpdateDestroyAPIView, AuthorListCreateAPIView, AuthorDetailUpdateDestroyAPIView, PostListCreateAPIView,
    PostListCreateAPIView, PostDetailUpdateDestroyAPIView
)

urlpatterns = [
    path('books/', BookListAPIView.as_view()),
    path('books/<int:pk>/', BookDetailUpdateDestroyAPIView.as_view()),

    path('articles/', ArticleListAPIView.as_view()),
    path('articles/<int:pk>/', ArticleDetailUpdateDestroyAPIView.as_view()),

    path('authors/', AuthorListCreateAPIView.as_view()),
    path('authors/<int:pk>/', AuthorDetailUpdateDestroyAPIView.as_view()),

    path('posts/', PostListCreateAPIView.as_view()),
    path('posts/<int:pk>/', PostDetailUpdateDestroyAPIView.as_view()),
]
