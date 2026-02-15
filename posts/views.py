from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Posts, Comment, Like
from notifications.models import Notification

@login_required
def create_post(request):
    if request.method == 'POST':
        image = request.FILES.get('image')
        caption = request.POST.get('caption')

        if image:
            Posts.objects.create(
                user=request.user,
                image=image,
                caption=caption
            )
            return redirect('feed')

    return render(request, 'posts/create_post.html')


@login_required
def my_posts(request):
    posts = Posts.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(request, 'posts/my_posts.html', {
        'posts': posts
    })


@login_required
def feed(request):
    profile = request.user.profile

    following_users = profile.following.all()

    posts = Posts.objects.filter(
        user__profile__in=following_users
    ) | Posts.objects.filter(user=request.user)

    posts = posts.order_by('-created_at').distinct()

    return render(request, "posts/feed.html", {
        "posts": posts
    })


@login_required
def add_comment(request, post_id):
    post = get_object_or_404(Posts, id=post_id)
    if request.method == "POST":
       text = request.POST.get("text")
       
       if text:
            Comment.objects.create(
                user=request.user,
                post=post,
                text=text
        )

    if post.user != request.user:
        Notification.objects.create(
            sender=request.user,
            receiver=post.user,
            message=f"{request.user.username} commented: {text}"
        )
   

    return redirect("feed")


@login_required
def toggle_like(request, post_id):
    post = Posts.objects.get( id=post_id)

    like, created = Like.objects.get_or_create(
        user=request.user,
        post=post
    )

    if created and post.user != request.user:
            Notification.objects.create(
                sender=request.user,
                receiver=post.user,
                post=post,
                message=f"{request.user.username} liked your post"
            )
    else:
        like.delete()

    return redirect("feed")


@login_required
def delete_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)

    if comment.user == request.user:
        comment.delete()

    return redirect('feed')

