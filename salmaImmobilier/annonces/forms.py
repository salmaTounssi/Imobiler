"""
Formulaires de gestion des annonces
"""
from django import forms
from .models import Annonce, Image


class AnnonceForm(forms.ModelForm):
    """Formulaire de création/modification d'annonce"""

    class Meta:
        model = Annonce
        fields = [
            'titre', 'description', 'prix', 'ville', 'adresse',
            'surface', 'nb_chambres', 'nb_salles_bain',
            'type_bien', 'type_transaction',
            'meuble', 'parking', 'piscine', 'ascenseur', 'terrasse',
        ]
        widgets = {
            'titre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex: Bel appartement 3 pièces vue mer',
                'id': 'id_titre'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Décrivez votre bien en détail...',
                'id': 'id_description'
            }),
            'prix': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '5000',
                'min': '0',
                'id': 'id_prix'
            }),
            'ville': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Casablanca, Rabat, Marrakech...',
                'id': 'id_ville',
                'list': 'villes-list'
            }),
            'adresse': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '12 Rue Mohammed V, Quartier des Fleurs',
                'id': 'id_adresse'
            }),
            'surface': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '80',
                'min': '1',
                'id': 'id_surface'
            }),
            'nb_chambres': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0',
                'id': 'id_nb_chambres'
            }),
            'nb_salles_bain': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0',
                'id': 'id_nb_salles_bain'
            }),
            'type_bien': forms.Select(attrs={
                'class': 'form-select',
                'id': 'id_type_bien'
            }),
            'type_transaction': forms.Select(attrs={
                'class': 'form-select',
                'id': 'id_type_transaction'
            }),
            'meuble': forms.CheckboxInput(attrs={'class': 'form-check-input', 'id': 'id_meuble'}),
            'parking': forms.CheckboxInput(attrs={'class': 'form-check-input', 'id': 'id_parking'}),
            'piscine': forms.CheckboxInput(attrs={'class': 'form-check-input', 'id': 'id_piscine'}),
            'ascenseur': forms.CheckboxInput(attrs={'class': 'form-check-input', 'id': 'id_ascenseur'}),
            'terrasse': forms.CheckboxInput(attrs={'class': 'form-check-input', 'id': 'id_terrasse'}),
        }
        labels = {
            'titre': 'Titre de l\'annonce',
            'description': 'Description',
            'prix': 'Prix (MAD/mois pour location)',
            'ville': 'Ville',
            'adresse': 'Adresse complète',
            'surface': 'Surface (m²)',
            'nb_chambres': 'Nombre de chambres',
            'nb_salles_bain': 'Salles de bain',
            'type_bien': 'Type de bien',
            'type_transaction': 'Type de transaction',
        }

    def clean_prix(self):
        prix = self.cleaned_data.get('prix')
        if prix and prix <= 0:
            raise forms.ValidationError("Le prix doit être supérieur à 0.")
        return prix


class ImageForm(forms.ModelForm):
    """Formulaire d'upload d'image pour une annonce"""

    class Meta:
        model = Image
        fields = ['url', 'principale']
        widgets = {
            'url': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*',
                'id': 'id_image_upload'
            }),
            'principale': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
                'id': 'id_principale'
            }),
        }
        labels = {
            'url': 'Sélectionner une image',
            'principale': 'Image principale',
        }


# Formset pour plusieurs images
ImageFormSet = forms.inlineformset_factory(
    Annonce, Image,
    form=ImageForm,
    extra=5,
    max_num=10,
    can_delete=True
)


class RechercheForm(forms.Form):
    """Formulaire de recherche et filtrage des annonces"""

    q = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control form-control-lg',
            'placeholder': 'Ville, quartier, type de bien...',
            'id': 'id_recherche_q'
        })
    )
    type_bien = forms.ChoiceField(
        required=False,
        choices=[('', 'Tous les types')] + Annonce.TYPE_BIEN_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select', 'id': 'id_recherche_type'})
    )
    type_transaction = forms.ChoiceField(
        required=False,
        choices=[('', 'Location & Vente')] + Annonce.TYPE_TRANSACTION_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select', 'id': 'id_recherche_transaction'})
    )
    prix_min = forms.DecimalField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Prix min',
            'min': '0',
            'id': 'id_prix_min'
        })
    )
    prix_max = forms.DecimalField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Prix max',
            'min': '0',
            'id': 'id_prix_max'
        })
    )
    surface_min = forms.DecimalField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Surface min (m²)',
            'min': '0',
            'id': 'id_surface_min'
        })
    )
    surface_max = forms.DecimalField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Surface max (m²)',
            'min': '0',
            'id': 'id_surface_max'
        })
    )
    tri = forms.ChoiceField(
        required=False,
        choices=[
            ('-date_publication', 'Plus récentes'),
            ('date_publication', 'Plus anciennes'),
            ('prix', 'Prix croissant'),
            ('-prix', 'Prix décroissant'),
            ('surface', 'Surface croissante'),
            ('-surface', 'Surface décroissante'),
        ],
        widget=forms.Select(attrs={'class': 'form-select', 'id': 'id_tri'})
    )
