# produits/models.py

from django.db import models

class Produit(models.Model):

    CATEGORIE_CHOICES = [
        ('smartphone', 'Smartphone'),
        ('laptop', 'Laptop'),
    ]

    MARQUE_CHOICES = [
        ('samsung', 'Samsung'),
        ('apple', 'Apple'),
        ('xiaomi', 'Xiaomi'),
        ('huawei', 'Huawei'),
        ('oppo', 'Oppo'),
        ('hp', 'HP'),
        ('dell', 'Dell'),
        ('lenovo', 'Lenovo'),
        ('asus', 'Asus'),
        ('autre', 'Autre'),
    ]

    # Infos générales
    marque       = models.CharField(max_length=100, choices=MARQUE_CHOICES)
    nom          = models.CharField(max_length=200)  # ex: "Samsung Galaxy S24"
    categorie    = models.CharField(max_length=20, choices=CATEGORIE_CHOICES)
    description  = models.TextField(blank=True)
    image        = models.URLField(blank=True)
    prix         = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    url_source   = models.URLField(blank=True)  # lien GSMArena ou Jumia

    # Specs communes
    ecran        = models.CharField(max_length=100, blank=True)   # ex: "6.7 pouces AMOLED"
    processeur   = models.CharField(max_length=100, blank=True)   # ex: "Snapdragon 8 Gen 3"
    ram          = models.CharField(max_length=50, blank=True)    # ex: "8 Go"
    stockage     = models.CharField(max_length=50, blank=True)    # ex: "256 Go"
    batterie     = models.CharField(max_length=100, blank=True)   # ex: "5000 mAh"
    os           = models.CharField(max_length=100, blank=True)   # ex: "Android 14"

    # Specs smartphones uniquement
    camera_principale = models.CharField(max_length=100, blank=True)  # ex: "200 MP"
    camera_frontale   = models.CharField(max_length=50, blank=True)
    charge_rapide     = models.CharField(max_length=50, blank=True)   # ex: "45W"
    charge_sans_fil   = models.BooleanField(default=False)
    nfc               = models.BooleanField(default=False)
    waterproof        = models.CharField(max_length=20, blank=True)   # ex: "IP68"

    # Specs laptops uniquement
    gpu           = models.CharField(max_length=100, blank=True)  # ex: "RTX 4060"
    poids         = models.CharField(max_length=50, blank=True)   # ex: "1.8 kg"
    autonomie     = models.CharField(max_length=50, blank=True)   # ex: "10h"
    connectique   = models.CharField(max_length=200, blank=True)  # ex: "2x USB-C, HDMI"
    annee_sortie = models.IntegerField(null=True, blank=True)  # ex: 2024

    date_ajout   = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.marque} — {self.nom}"