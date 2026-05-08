from django.urls import path
from . import views

urlpatterns = [
    path('',                    views.liste_produits,    name='liste_produits'),
    path('<int:pk>/',           views.detail_produit,    name='detail_produit'),
    path('ajouter/',            views.ajouter_produit,   name='ajouter_produit'),
    path('<int:pk>/modifier/',  views.modifier_produit,  name='modifier_produit'),
    path('<int:pk>/supprimer/', views.supprimer_produit, name='supprimer_produit'),
    path('api/', views.ProduitListAPI.as_view(), name='api_produits'),
    path('api/<int:pk>/', views.ProduitDetailAPI.as_view(), name='api_produit_detail'),
]