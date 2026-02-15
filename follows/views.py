from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from accounts.models import Profile


@login_required
def follow_unfollow(request, username):
    target_user = get_object_or_404(User, username=username)
    
    profile = request.user.profile

    if target_user.profile in profile.following.all():
        profile.following.remove(target_user.profile)
    else:
        profile.following.add(target_user.profile)

    return redirect("suggestions")


def followers_list(request, username):
    user = get_object_or_404(User, username=username)
    followers = user.profile.followers.all()

    return render(request, "follows/followers.html", {
        "profile_user": user,
        "followers": followers
    })


def following_list(request, username):
    user = get_object_or_404(User, username=username)
    following = user.profile.following.all()

    return render(request, "follows/following.html", {
        "profile_user": user,
        "following": following
    })


@login_required
def suggestions(request):
    profile = request.user.profile

    following = profile.following.all()

    users = User.objects.exclude(id=request.user.id).exclude(
        id__in=[u.id for u in following]
    )

    return render(request, "follows/suggestions.html", {
        "users": users,
        "following": following
    })