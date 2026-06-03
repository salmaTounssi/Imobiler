"""
Formulaires d'inscription et connexion
"""
from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import Utilisateur


class InscriptionForm(forms.ModelForm):
    """Formulaire d'inscription avec confirmation de mot de passe"""

    password1 = forms.CharField(
        label="Mot de passe",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Mot de passe',
            'id': 'id_password1'
        }),
        min_length=8,
        help_text="Minimum 8 caractères"
    )
    password2 = forms.CharField(
        label="Confirmer le mot de passe",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirmer le mot de passe',
            'id': 'id_password2'
        })
    )

    class Meta:
        model = Utilisateur
        fields = ['nom', 'email', 'role', 'telephone']
        widgets = {
            'nom': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Votre nom complet',
                'id': 'id_nom'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'votre@email.com',
                'id': 'id_email'
            }),
            'role': forms.Select(attrs={
                'class': 'form-select',
                'id': 'id_role'
            }),
            'telephone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+212 6XX XXX XXX',
                'id': 'id_telephone'
            }),
        }
        labels = {
            'nom': 'Nom complet',
            'email': 'Adresse email',
            'role': 'Je suis',
            'telephone': 'Téléphone (optionnel)',
        }

    def clean_password2(self):
        p1 = self.cleaned_data.get('password1')
        p2 = self.cleaned_data.get('password2')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError("Les mots de passe ne correspondent pas.")
        return p2

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        if commit:
            user.save()
        return user


class ConnexionForm(AuthenticationForm):
    """Formulaire de connexion personnalisé"""

    username = forms.EmailField(
        label="Adresse email",
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'votre@email.com',
            'autofocus': True,
            'id': 'id_email_login'
        })
    )
    password = forms.CharField(
        label="Mot de passe",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Mot de passe',
            'id': 'id_password_login'
        })
    )


class ProfilForm(forms.ModelForm):
    """Formulaire de modification du profil"""

    class Meta:
        model = Utilisateur
        fields = ['nom', 'telephone', 'photo_profil']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'telephone': forms.TextInput(attrs={'class': 'form-control'}),
            'photo_profil': forms.FileInput(attrs={'class': 'form-control'}),
        }
