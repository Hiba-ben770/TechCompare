from django.db import models
from django.contrib.auth.models import AbstractUser


class Utilisateur(AbstractUser):
    ROLE_CHOICES = [
        ('visiteur', 'Visiteur'),
        ('membre', 'Membre'),
        ('admin', 'Administrateur'),
    ]
    role             = models.CharField(max_length=20, choices=ROLE_CHOICES, default='membre')
    telephone        = models.CharField(max_length=20, blank=True)
    date_inscription = models.DateTimeField(auto_now_add=True)
    favoris          = models.ManyToManyField(
        'produits.Produit',
        blank=True,
        related_name='mis_en_favoris'
    )

    def __str__(self):
        return self.username