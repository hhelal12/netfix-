from django import forms

from users.models import Company


class CreateNewService(forms.Form):
    name = forms.CharField(max_length=40)
    description = forms.CharField(widget=forms.Textarea, label='Description')
    price_hour = forms.DecimalField(decimal_places=2, max_digits=5, min_value=0.00)
    field = forms.ChoiceField(choices=(), required=True)

    def __init__(self, *args, choices=None, **kwargs):
        super(CreateNewService, self).__init__(*args, **kwargs)
        if choices:
            self.fields['field'].choices = choices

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