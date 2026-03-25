from django import forms
from .models import *

class Destination_form(forms.ModelForm):
    class Meta:
        model = Destination
        fields = '__all__'