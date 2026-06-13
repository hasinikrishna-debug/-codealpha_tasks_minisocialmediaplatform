from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout
from .models import Post, Comment, Like, Follow


def home(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'home.html', {'posts': posts})


def register(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = User.objects.create_user(
            username=username,
            password=password
        )

        login(request, user)

        return redirect('/')

    return render(request, 'register.html')


def user_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect('/')

    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    return redirect('/')


def create_post(request):
    if request.method == "POST":
        content = request.POST['content']

        Post.objects.create(
            user=request.user,
            content=content
        )

        return redirect('/')

    return render(request, 'create_post.html')


def add_comment(request, post_id):
    post = Post.objects.get(id=post_id)

    if request.method == "POST":
        text = request.POST['text']

        Comment.objects.create(
            post=post,
            user=request.user,
            text=text
        )

        return redirect('/')

    return render(request, 'comment.html', {'post': post})


def like_post(request, post_id):
    post = Post.objects.get(id=post_id)

    Like.objects.get_or_create(
        user=request.user,
        post=post
    )

    return redirect('/')


def profile(request, user_id):
    profile_user = User.objects.get(id=user_id)

    posts = Post.objects.filter(
        user=profile_user
    ).order_by('-created_at')

    return render(
        request,
        'profile.html',
        {
            'profile_user': profile_user,
            'posts': posts
        }
    )


def follow_user(request, user_id):
    user_to_follow = User.objects.get(id=user_id)

    if request.user != user_to_follow:
        Follow.objects.get_or_create(
            follower=request.user,
            following=user_to_follow
        )

    return redirect(f'/profile/{user_id}/')
 