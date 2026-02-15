from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_post, name='create_post'),
    path('my-posts/', views.my_posts, name='my_posts'),
    path('feed/', views.feed, name='feed'),
    path("comment/<int:post_id>/", views.add_comment, name="add_comment"),
    path("like/<int:post_id>/", views.toggle_like, name="toggle_like"),
    path('delete-comment/<int:comment_id>/', 
        views.delete_comment, 
        name='delete_comment'),

]