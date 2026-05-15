from django import forms
from .models import Appointment, ContactMessage


class AppointmentForm(forms.ModelForm):
    """Форма записи на приём"""
    preferred_date = forms.DateField(
        label='Желаемая дата',
        widget=forms.DateInput(attrs={'type': 'date'}),
        required=False
    )

    class Meta:
        model = Appointment
        fields = ['client_name', 'phone', 'email', 'pet_name', 'pet_type',
                  'symptoms', 'service', 'preferred_date']
        widgets = {
            'symptoms': forms.Textarea(attrs={'rows': 4}),
        }


class ContactForm(forms.ModelForm):
    """Форма обратной связи"""
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 5}),
        }