from django import forms
from .models import Service
from users.models import Company


class CreateNewService(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['name', 'description', 'price_hour', 'field']

    def __init__(self, *args, company=None, **kwargs):
        super().__init__(*args, **kwargs)
        
        if company:
            if company.field != 'All in One':
                # Limit field choices to the company's designated field
                self.fields['field'].choices = [(company.field, company.field)]
            else:
                # Allow all fields for "All in One" companies
                self.fields['field'].choices = Service.FIELD_CHOICES
                # Optional: Remove the initial empty choice if not desired
                # del self.fields['field'].choices[0]
        
        self.fields['name'].widget.attrs['placeholder'] = 'Enter Service Name'
        self.fields['description'].widget.attrs['placeholder'] = 'Enter Description'
        self.fields['price_hour'].widget.attrs['placeholder'] = 'Enter Price per Hour'
        self.fields['name'].widget.attrs['autocomplete'] = 'off'


class RequestServiceForm(forms.Form):
    hours = forms.IntegerField(min_value=1, label='Hours Needed')
    address = forms.CharField(max_length=100, label='Address')

    def __init__(self, *args, **kwargs):
        super(RequestServiceForm, self).__init__(*args, **kwargs)
        
        self.fields['hours'].widget.attrs['placeholder'] = 'Enter Hours'
        self.fields['address'].widget.attrs['placeholder'] = 'Enter Address'