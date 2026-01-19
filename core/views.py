from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import User
from .models import Post, Comment, Profile
from django.contrib import messages


def index_view(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'index.html', {'posts': posts})


def register_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        number = request.POST.get('number')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password == confirm_password:
            if User.objects.filter(username=username).exists():
                messages.error(request, "Bu username band!")
            else:
                user = User.objects.create_user(username=username, password=password)
                Profile.objects.create(user=user, number=number)
                login(request, user)
                return redirect('index')
        else:
            messages.error(request, "Parollar mos kelmadi!")
    return render(request, 'register.html')


def login_view(request):
    if request.method == "POST":
        u_name = request.POST.get('username')
        passw = request.POST.get('password')
        user = authenticate(username=u_name, password=passw)
        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            messages.error(request, "Username yoki parol xato!")
    return render(request, 'login.html')


def add_post_view(request):
    if request.method == "POST":
        title = request.POST.get('title')
        content = request.POST.get('content')
        img_file = request.FILES.get('img')

        if request.user.is_authenticated:
            Post.objects.create(title=title, content=content, img=img_file, author=request.user)
            return redirect('index')
        else:
            messages.error(request, "Post qo'shish uchun tizimga kiring!")
    return render(request, 'add-post.html')


def filter_author_view(request):
    author_id = request.GET.get('author_id')
    authors = User.objects.all()
    posts = Post.objects.all()

    if author_id:
        posts = posts.filter(author_id=author_id)

    return render(request, 'filter-author.html', {'posts': posts, 'authors': authors})


def add_comment_view(request, post_id):
    if request.method == "POST" and request.user.is_authenticated:
        try:
            post = Post.objects.get(id=post_id)
            text = request.POST.get('comment_text')
            Comment.objects.create(post=post, author=request.user, text=text)
        except Post.DoesNotExist:
            messages.error(request, "Post topilmadi!")

    return redirect('index')