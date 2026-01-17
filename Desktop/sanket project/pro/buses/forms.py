from django import forms

class BusSearchForm(forms.Form):
    source_city = forms.CharField(max_length=100)
    destination_city = forms.CharField(max_length=100)
    journey_date = forms.DateField(widget=forms.DateInput(attrs={"type": "date"}))
