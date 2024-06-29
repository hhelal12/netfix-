from django.urls import path
from . import views as v

app_name = "main"

urlpatterns = [
    path('', v.home, name='home'),
    path('logout/', v.logout, name='logout'),
    path('login/', v.login, name='login'),
    path('signup/customer/', v.signup_customer, name='signup_customer'),
    path('signup/company/', v.signup_company, name='signup_company')
]
