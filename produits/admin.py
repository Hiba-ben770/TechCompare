from django.contrib import admin
from .models import Produit

@admin.register(Produit)
class ProduitAdmin(admin.ModelAdmin):
    list_display = ['marque', 'nom', 'categorie', 'ram', 'stockage', 'prix', 'date_ajout']
    list_filter = ['categorie', 'marque', 'charge_sans_fil', 'nfc']
    search_fields = ['marque', 'nom', 'processeur']
    list_editable = ['prix']
    ordering = ['-date_ajout']