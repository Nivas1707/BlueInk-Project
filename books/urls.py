"""URL configuration for books app."""
from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.create_book, name='create_book'),
    path('list/', views.list_books, name='book_list'),
]
