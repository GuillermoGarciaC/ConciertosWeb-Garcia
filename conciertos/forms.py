from django import forms
from .models import Concierto

class ConciertoForm(forms.ModelForm):
    class Meta:
        model = Concierto
        fields = ['nombre', 'fecha', 'lugar', 'precio']
