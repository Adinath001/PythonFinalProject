from django import forms

class BookingForm(forms.Form):
    passenger_name = forms.CharField(max_length=100)
    passenger_age = forms.IntegerField()
    passenger_gender = forms.ChoiceField(
        choices=[("Male", "Male"), ("Female", "Female"), ("Other", "Other")]
    )
    selected_seats = forms.CharField(widget=forms.HiddenInput)
