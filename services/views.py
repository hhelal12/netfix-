from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Service, ServiceRequest
from .forms import CreateNewService, RequestServiceForm
from users.models import Company, Customer
from django.core.exceptions import PermissionDenied


SERVICE_CHOICES = [
    ('Air Conditioner', 'Air Conditioner'),
    ('All in One', 'All in One'),
    ('Carpentry', 'Carpentry'),
    ('Electricity', 'Electricity'),
    ('Gardening', 'Gardening'),
    ('Home Machines', 'Home Machines'),
    ('House Keeping', 'House Keeping'),
    ('Interior Design', 'Interior Design'),
    ('Locks', 'Locks'),
    ('Painting', 'Painting'),
    ('Plumbing', 'Plumbing'),
    ('Water Heaters', 'Water Heaters'),
]

def service_list(request):
    services = Service.objects.all().order_by('-date')  # Order by date descending
    return render(request, 'services/list.html', {'services': services})


def index(request, id):
    service = Service.objects.get(id=id)
    return render(request, 'services/single_service.html', {'service': service})

@login_required
def create(request):
    company = request.user.company
    
    if request.method == 'POST':
        form = CreateNewService(request.POST, company=company)
        if form.is_valid():
            service = form.save(commit=False)
            
            # Check if the company is "All in One" or matches the service field
            if company.field == 'All in One' or service.field == company.field:
                service.company = company
                service.save()
                return redirect('services_list')
            else:
                raise PermissionDenied("You are not authorized to create services in this field.")
    else:
        form = CreateNewService(company=company)
    
    return render(request, 'services/create.html', {'form': form})


def service_field(request, field):
    # search for the service present in the url
    field = field.replace('-', ' ').title()
    services = Service.objects.filter(field=field)
    return render(request, 'services/field.html', {'services': services, 'field': field})

@login_required
def request_service(request, id):
    service = get_object_or_404(Service, id=id)
    if request.method == 'POST':
        form = RequestServiceForm(request.POST)
        if form.is_valid():
            hours = form.cleaned_data['hours']
            address = form.cleaned_data['address']
            customer = request.user.customer

            # Create and save the service request
            service_request = ServiceRequest.objects.create(
                customer=customer,
                service=service,
                address=address,
                service_time=hours
            )
            print(service_request)  # Debugging output
            return redirect('succes')
    else:
        form = RequestServiceForm()

    return render(request, 'services/request_service.html', {'form': form, 'service': service})


@login_required
def success(request):
    previous = ServiceRequest.objects.filter(customer=request.user.customer).order_by('-request_date')[:3]

    # Calculate total cost for each service request
    for service_request in previous:
        service_request.total_cost = service_request.service.price_hour * service_request.service_time

    return render(request, 'services/success_page.html', {'previous': previous})