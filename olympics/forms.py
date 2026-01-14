from django import forms
from .models import Event

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['event', 'sport']
        labels = {
            'event': 'Название события',
            'sport': 'Вид спорта',
        }