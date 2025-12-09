"""URL configuration for authors app."""
from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.create_author, name='create_author'),
    path('list/', views.list_authors, name='author_list'),
    path('<int:author_id>/approve/', views.approve_author, name='approve_author'),
]
