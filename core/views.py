from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.http import JsonResponse
from .forms import RegisterForm, PostForm, CommentForm, ProfileForm
from .models import Profile, Post, Comment
from django.contrib.auth.models import User

def index(request):
    posts = Post.objects.all().order_by('-created_at')
    form = PostForm()
    profile = Profile.objects.get(user=request.user) if request.user.is_authenticated else None
    return render(request, 'core/index.html', {
        'posts': posts,
        'form': form,
        'profile': profile
    })
def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('core:index')
    else:
        form = RegisterForm()
    return render(request, 'core/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('core:index')
    else:
        form = AuthenticationForm()
    return render(request, 'core/login.html', {'form': form})

@login_required
def logout_view(request):
    logout(request)
    return redirect('core:index')

@login_required
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user.profile
            post.save()
    return redirect('core:index')

def post_detail(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    comment_form = CommentForm()
    return render(request, 'core/post_detail.html', {'post': post, 'comment_form': comment_form})

@login_required
def like_toggle(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    profile = request.user.profile
    if profile in post.liked_by.all():
        post.liked_by.remove(profile)
        liked = False
    else:
        post.liked_by.add(profile)
        liked = True
    return JsonResponse({'liked': liked, 'likes_count': post.likes_count()})

@login_required
def follow_toggle(request, username):
    target_user = get_object_or_404(User, username=username)
    target_profile = target_user.profile
    user = request.user

    if target_profile.is_followed_by(user):
        target_profile.followers.remove(user)
        following = False
    else:
        target_profile.followers.add(user)
        following = True

    return JsonResponse({
        'following': following,
        'followers_count': target_profile.followers.count()
    })

@login_required
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user.profile
            comment.save()
            return JsonResponse({'ok': True, 'author': comment.author.user.username, 'content': comment.content, 'created_at': comment.created_at.strftime('%Y-%m-%d %H:%M')})
    return JsonResponse({'ok': False})

@login_required
def profile_view(request, username):
    user = get_object_or_404(User, username=username)
    profile = user.profile
    posts = profile.posts.all().order_by('-created_at')
    is_following = False
    if request.user.is_authenticated:
        is_following = profile in request.user.profile.following.all()
    return render(request, 'core/profile.html', {'profile': profile, 'posts': posts, 'is_following': is_following})

@login_required
def edit_profile(request):
    profile = request.user.profile
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('core:profile', username=request.user.username)
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'core/edit_profile.html', {'form': form})



