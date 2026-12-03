from .models import Watch
from django import forms

class WatchForm(forms.ModelForm):
    class Meta:
        model = Watch
        fields = "__all__"
        widgets = {
            'watch_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter timepiece name'}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0.00'}),
            # ... apply to other fields
        }