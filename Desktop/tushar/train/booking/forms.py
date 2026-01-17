from django import forms
from .models import Passenger
from django.forms import formset_factory
from .models import UserProfile


class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ('phone', 'address', 'id_type', 'id_number')
        widgets = {
            'address': forms.Textarea(attrs={'rows':3}),
        }

class TrainSearchForm(forms.Form):
    source = forms.CharField(max_length=100)
    destination = forms.CharField(max_length=100)
    travel_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    class_type = forms.ChoiceField(choices=[('', 'Any')] + [(c,c) for c in ['SL','3A','2A','1A']], required=False)

class PassengerForm(forms.Form):
    name = forms.CharField(max_length=200)
    age = forms.IntegerField(min_value=0)
    gender = forms.ChoiceField(choices=[('M','Male'),('F','Female'),('O','Other')])

PassengerFormSet = formset_factory(PassengerForm, extra=1)
