from django.shortcuts import render, redirect
from .forms import LoginForm, RegisterForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout


def index(request):
    return render(request, 'app/index.html')

def loginUser(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data.get('name')
            password = form.cleaned_data.get('password')

            user = authenticate(request, username=name, password=password)
            if user is not None:
                login(request, user)
                return render(request, 'app/index.html')
            else:
                return render(request, 'app/login.html', {'form': form, 'error': 'No user'})
        else:
            return render(request, 'app/login.html', {'form': form, 'error': 'forms is not valid'})
    else:
        form = LoginForm()
        return render(request, 'app/login.html', {'form': form})

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data.get('name')
            password = form.cleaned_data.get('password')
            checkPassword = form.cleaned_data.get('checkPassword')
            if checkPassword == password:
                user = User.objects.create_user(username=name, password=password)
                user.save()
                return render(request, 'app/login.html')
            else:
                return render(request, 'app/register.html', {'form': form, 'error': 'Password does not match'})
        else:
            return render(request, 'app/register.html', {'form': form, 'error': 'forms is not valid'})
    else:
        form = RegisterForm()
        return render(request, 'app/register.html', {'form': form})

def logoutUser(request):
    logout(request)
    return redirect('index')