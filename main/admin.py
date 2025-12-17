from django.contrib import admin

from .models import Book, Article, Author, Post


admin.site.register(Book)
admin.site.register(Article)
admin.site.register(Author)
admin.site.register(Post)

