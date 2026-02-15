from django.urls import path
from .views import signup_view, login_view, logout_view, edit_profile, profile,my_profile,  follow_unfollow, following_list, followers_list


urlpatterns = [
    path('signup/', signup_view, name='signup'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('edit/', edit_profile, name='edit_profile'),
    path('profile/<str:username>/',profile, name='profile'),
    path('follows/<str:username>/', follow_unfollow, name='follow_unfollow'),
    path("follows/<str:username>/following/", following_list, name="following_list"),
    path("follows/<str:username>/followers/", followers_list, name="followers_list"),
    path("profile/", my_profile, name="my_profile"),

]