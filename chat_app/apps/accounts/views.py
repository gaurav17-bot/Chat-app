from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

@login_required(login_url='login')
def home(request):
    users = User.objects.all()
    return render(request, "accounts/accounts.html", {"users": users})


def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'accounts/login.html')


def register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        user = User.objects.create_user(username=username, password=password)
        login(request, user)  # Auto-login after registration
        return redirect('home')

    return render(request, 'accounts/register.html')


def user_logout(request):
    logout(request)
    return redirect('login')


@login_required(login_url='login')
def searched(request):
    query = request.GET.get('query', '')
    users = User.objects.filter(username__icontains=query)
    return render(request, "accounts/accounts.html", {"users": users})
