"""Admin configuration for books."""
from django.contrib import admin
from .models import Book

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'genre', 'created_at')
    list_filter = ('genre', 'created_at', 'author')
    search_fields = ('title', 'genre', 'author__name')
    readonly_fields = ('created_at',)
