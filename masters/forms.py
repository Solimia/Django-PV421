from django import forms
from django.forms import ModelForm
from django.core.validators import MinValueValidator, MaxValueValidator

from masters.models import Master

class MasterForm(ModelForm):
    class Meta:
        model = Master
        fields = ["name", "photo", "experience", "birthdate", "position", "gender", "phone"]
        widgets = {
            'birthdate': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            "photo": forms.ClearableFileInput(attrs={'class': 'form-control'}),
            "position": forms.Select(attrs={'class': 'form-select'}),
            "gender": forms.Select(attrs={'class': 'form-select'}),
            "name": forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter master name'}),
            "experience": forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter years of experience'}),
            "phone": forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter phone number', "type": "tel"}),
        }