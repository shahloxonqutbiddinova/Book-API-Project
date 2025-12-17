from rest_framework.generics import GenericAPIView, ListAPIView, RetrieveAPIView, UpdateAPIView, DestroyAPIView, ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.response import Response
from rest_framework import status
from .models import Book, Article, Author, Post
from .serializers import BookSerializer, ArticleSerializer, AuthorSerializer, PostSerializer


class BookListAPIView(ListAPIView, GenericAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class BookDetailUpdateDestroyAPIView(RetrieveAPIView, UpdateAPIView, DestroyAPIView, GenericAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class ArticleListAPIView(ListAPIView, GenericAPIView):
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer


    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ArticleDetailUpdateDestroyAPIView(RetrieveAPIView, UpdateAPIView, DestroyAPIView, GenericAPIView):
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer


class AuthorListCreateAPIView(ListCreateAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer

class AuthorDetailUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer


class PostListCreateAPIView(ListCreateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer

class PostDetailUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
