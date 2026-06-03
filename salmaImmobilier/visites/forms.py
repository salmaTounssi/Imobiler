"""
Formulaire de demande de visite
"""
from django import forms
from .models import DemandeVisite
import datetime


class DemandeVisiteForm(forms.ModelForm):
    """Formulaire de demande de visite rattaché à une annonce"""

    class Meta:
        model = DemandeVisite
        fields = ['message', 'date_souhaitee', 'heure_souhaitee', 'telephone_contact']
        widgets = {
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Bonjour, je souhaite visiter ce bien. Je suis disponible...',
                'id': 'id_message_visite'
            }),
            'date_souhaitee': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
                'id': 'id_date_visite',
                'min': datetime.date.today().isoformat()
            }),
            'heure_souhaitee': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time',
                'id': 'id_heure_visite'
            }),
            'telephone_contact': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+212 6XX XXX XXX',
                'id': 'id_tel_contact'
            }),
        }
        labels = {
            'message': 'Votre message',
            'date_souhaitee': 'Date de visite souhaitée',
            'heure_souhaitee': 'Heure souhaitée (optionnel)',
            'telephone_contact': 'Téléphone de contact (optionnel)',
        }

    def clean_date_souhaitee(self):
        date = self.cleaned_data.get('date_souhaitee')
        if date and date < datetime.date.today():
            raise forms.ValidationError("La date de visite ne peut pas être dans le passé.")
        return date
