from django.db import models
from utilisateurs.models import Utilisateur
from produits.models import Produit

class Comparaison(models.Model):
    utilisateur   = models.ForeignKey(Utilisateur, on_delete=models.CASCADE, related_name='comparaisons')
    produits      = models.ManyToManyField(Produit, related_name='comparaisons')
    nom           = models.CharField(max_length=200, blank=True)
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comparaison de {self.utilisateur} - {self.date_creation.date()}"
