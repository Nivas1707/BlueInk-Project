"""Admin configuration for authors."""
from django.contrib import admin
from .models import Author

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'status', 'number_of_books', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('name', 'email')
    readonly_fields = ('created_at',)
