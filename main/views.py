from pyexpat.errors import messages
from django.shortcuts import redirect, render
from django.contrib.auth import authenticate, login as django_login, logout as django_logout



def home(request):
    return render(request, "main/home.html", {})

def logout(request):
    django_logout(request)
    return render(request, "main/logout.html")

def login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            django_login(request, user)
            return redirect('main:home')
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, "main/login.html")