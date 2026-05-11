from django.contrib import admin
from .models import Produit

@admin.register(Produit)
class ProduitAdmin(admin.ModelAdmin):
    list_display = ['marque', 'modele', 'categorie', 'prix', 'ram', 'stockage']
    list_filter  = ['categorie', 'marque', 'os']
    search_fields = ['marque', 'modele', 'processeur']
    ordering = ['-date_ajout']