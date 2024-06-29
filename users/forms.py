from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError
from .models import User, Customer, Company

class DateInput(forms.DateInput):
    input_type = 'date'

class CustomerSignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    username = forms.CharField(required=True)
    date_of_birth = forms.DateField(widget=DateInput)

    class Meta:
        model = Customer
        fields = ('email', 'username', 'date_of_birth', 'password1', 'password2')

    def clean_email(self):
        email = self.cleaned_data['email']
        if User.objects.filter(email=email).exists():
            raise ValidationError("This email is already taken.")
        return email

    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username=username).exists():
            raise ValidationError("This username is already taken.")
        return username

class CompanySignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    username = forms.CharField(required=True)
    field_of_work = forms.CharField(required=True)

    class Meta:
        model = Company
        fields = ('email', 'username', 'field_of_work', 'password1', 'password2')

    def clean_email(self):
        email = self.cleaned_data['email']
        if User.objects.filter(email=email).exists():
            raise ValidationError("This email is already taken.")
        return email

    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username=username).exists():
            raise ValidationError("This username is already taken.")
        return username

class UserLoginForm(forms.Form):
    email = forms.EmailField(widget=forms.TextInput(attrs={'placeholder': 'Enter Email'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Enter Password'}))

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get('email')
        password = cleaned_data.get('password')

        if email and password:
            user = authenticate(email=email, password=password)
            if not user:
                raise forms.ValidationError("Invalid email or password.")
        
        return cleaned_data
