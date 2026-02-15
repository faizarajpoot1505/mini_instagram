from django.urls import path
from . import views

urlpatterns = [
    path("suggestions/", views.suggestions, name="suggestions"),
    path('<str:username>/followers/', views.followers_list, name='followers_list'),
    path('<str:username>/following/', views.following_list, name='following_list'),
    path('<str:username>/', views.follow_unfollow, name='follow_unfollow'),
]
