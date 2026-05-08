# produits/forms.py

from django import forms
from .models import Produit

class ProduitForm(forms.ModelForm):
    class Meta:
        model = Produit
        fields = [
            'marque', 'nom', 'categorie', 'description', 'image', 'prix', 'url_source',
            'ecran', 'processeur', 'ram', 'stockage', 'batterie', 'os',
            'camera_principale', 'camera_frontale', 'charge_rapide',
            'charge_sans_fil', 'nfc', 'waterproof',
            'gpu', 'poids', 'autonomie', 'connectique',
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
            'marque': forms.TextInput(attrs={'placeholder': 'ex: Samsung'}),
            'nom': forms.TextInput(attrs={'placeholder': 'ex: Galaxy S24 Ultra'}),
            'prix': forms.NumberInput(attrs={'step': '0.01', 'placeholder': 'MAD'}),
            'ecran': forms.TextInput(attrs={'placeholder': 'ex: 6.7" AMOLED 120Hz'}),
            'processeur': forms.TextInput(attrs={'placeholder': 'ex: Snapdragon 8 Gen 3'}),
        }