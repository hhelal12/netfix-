# main/views.py
from django.shortcuts import redirect, render
from django.contrib.auth import authenticate, login as django_login, logout as django_logout
from django.contrib import messages
from users.forms import CompanySignUpForm, CustomerSignUpForm
from services.models import Service  # Import Service model from services app
from django.db.models import Count

def home(request):
    services = Service.objects.annotate(num_requests=Count('servicerequest')).order_by('-num_requests')[:3]
    return render(request, "main/home.html", {'services': services})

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

def signup_choice(request):
    return render(request, 'users/register.html')

def signup_customer(request):
    if request.method == 'POST':
        form = CustomerSignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            django_login(request, user)
            return redirect('main:home')
    else:
        form = CustomerSignUpForm()
    return render(request, 'users/register_customer.html', {'form': form})

def signup_company(request):
    if request.method == 'POST':
        form = CompanySignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            django_login(request, user)
            return redirect('main:home')
    else:
        form = CompanySignUpForm()
    return render(request, 'main/signup_company.html', {'form': form})
