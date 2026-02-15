from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .forms import SignUpForm, ProfileForm
from follows.models import Follows
from posts.models import Posts
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Profile


# Create your views here.

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('feed')
    else:
        form = UserCreationForm()
    return render(request, 'accounts/signup.html', {'form': form})



def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('profile', username=user.username)  
    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')
 
@login_required
def my_profile(request):
    return redirect("profile", username=request.user.username)


def profile(request, username):
    user_obj = get_object_or_404(User, username=username)
    posts = Posts.objects.filter(user=user_obj).order_by("-created_at")
    is_following = False
    if request.user != user_obj:
        is_following = user_obj.profile in request.user.profile.following.all()
    return render(request, "accounts/profile.html", {"profile_user": user_obj, "posts": posts, "is_following": is_following})


@login_required
def edit_profile(request):
    profile = request.user.profile

    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile', username=request.user.username)
    else:
        form = ProfileForm(instance=profile)

    return render(request, 'accounts/edit_profile.html', {'form': form})


@login_required
def follow_unfollow(request, username):
    target_user = get_object_or_404(User, username=username)
    user_profile = request.user.profile
    target_profile = target_user.profile

    if target_profile in user_profile.following.all():
        user_profile.following.remove(target_profile)
    else:
        user_profile.following.add(target_profile)
    return redirect('profile', username=username)



def following_list(request, username):
    user_obj = get_object_or_404(User, username=username)
    following = user_obj.profile.following.all()
    return render(request, "follow/following.html", {
        "profile_user": user_obj,
        "following": following
    })


def followers_list(request, username):
    user_obj = get_object_or_404(User, username=username)
    followers = user_obj.profile.followers.all()
    return render(request, "follow/followers.html", {
        "profile_user": user_obj,
        "followers": followers
    })





