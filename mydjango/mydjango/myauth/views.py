from django.shortcuts import render, redirect
from django.http import HttpRequest, HttpResponse
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm

from .forms import UserLoginForm


def loginPage(request: HttpRequest):
    if request.user.is_authenticated:
        return redirect("home")
    
    page = "login"
    
    if request.method == "POST":
        username = request.POST.get("username").lower()
        password = request.POST.get("password")
        
        # try:
        #     user = User.objects.get(username=username)
        # except Exception:
        #     messages.error(request, "User does not exists")
            
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Username or password does not exist")
    form = UserLoginForm()
    context = {
        "form": form,
        "page": page
    }
    return render(request, "myauth/auth.html", context)


def registerUser(request: HttpRequest):
    if request.user.is_authenticated:
        return redirect("home")
    page = "register"
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.username = user.username.lower()
            user.save()
            return redirect("my_login")
        else:
            messages.error(request, "An error occurred during")
            form = UserCreationForm()
            context = {
                "page": page,
                "form": form
            }
            return render(request, "myauth/auth.html", context)
    else:
        form = UserCreationForm()
        context = {
            "page": page,
            "form": form
        }
        return render(request, "myauth/auth.html", context)


def home(request: HttpRequest):
    return render(request, "myauth/home.html")


def logoutUser(request: HttpRequest):
    if not request.user.is_authenticated:
        return redirect("my_login")
    logout(request)
    return redirect("home")


@login_required(login_url="my_login")
def protected(request: HttpRequest):
    return HttpResponse("Protected")
