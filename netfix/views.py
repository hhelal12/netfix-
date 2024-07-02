from django.shortcuts import render, get_object_or_404
from users.models import User, Company, Customer
from services.models import Service, ServiceRequest


def home(request):
    return render(request, 'users/home.html', {'user': request.user})


def customer_profile(request, name):
    customer = get_object_or_404(Customer, user__username=name)
    services_requested = ServiceRequest.objects.filter(customer=customer)

    return render(request, 'users/profile.html', {'user': customer.user, 'sh': services_requested})
    
    


def company_profile(request, name):
    # fetches the company user and all of the services available by it
    user = User.objects.get(username=name)
    services = Service.objects.filter(
        company=Company.objects.get(user=user)).order_by("-date")

    return render(request, 'users/profile.html', {'user': user, 'services': services})
