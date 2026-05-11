from django.db import models

class Produit(models.Model):
    CATEGORIE = [('smartphone', 'Smartphone'), ('laptop', 'Laptop')]

    categorie       = models.CharField(max_length=20, choices=CATEGORIE)
    marque          = models.CharField(max_length=100)
    modele          = models.CharField(max_length=100)
    prix            = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    image_url       = models.URLField(blank=True)
    source_url      = models.URLField(blank=True)
    date_ajout      = models.DateTimeField(auto_now_add=True)
    processeur      = models.CharField(max_length=200, blank=True)
    ram             = models.IntegerField(null=True, blank=True)
    stockage        = models.IntegerField(null=True, blank=True)
    batterie        = models.IntegerField(null=True, blank=True)
    os              = models.CharField(max_length=100, blank=True)
    taille_ecran    = models.FloatField(null=True, blank=True)
    camera          = models.IntegerField(null=True, blank=True)
    carte_graphique = models.CharField(max_length=200, blank=True)
    poids           = models.FloatField(null=True, blank=True)

    def __str__(self):
        return f"{self.marque} {self.modele}"