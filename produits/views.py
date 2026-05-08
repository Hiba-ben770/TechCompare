from django.shortcuts import render, get_object_or_404, redirect
from .models import Produit
from .forms import ProduitForm
from rest_framework import generics
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.pagination import PageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend, FilterSet, filters
from .serializers import ProduitSerializer


def liste_produits(request):
    produits = Produit.objects.all().order_by('-date_ajout')
    categorie = request.GET.get('categorie')
    marque    = request.GET.get('marque')
    prix_max  = request.GET.get('prix_max')
    if categorie:
        produits = produits.filter(categorie=categorie)
    if marque:
        produits = produits.filter(marque=marque)
    if prix_max:
        produits = produits.filter(prix__lte=prix_max)
    context = {
        'produits': produits,
        'categories': Produit.CATEGORIE_CHOICES,
        'marques': Produit.MARQUE_CHOICES,
    }
    return render(request, 'produits/liste.html', context)


def detail_produit(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    return render(request, 'produits/detail.html', {'produit': produit})


def ajouter_produit(request):
    if request.method == 'POST':
        form = ProduitForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_produits')
    else:
        form = ProduitForm()
    return render(request, 'produits/ajouter.html', {'form': form})


def modifier_produit(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    if request.method == 'POST':
        form = ProduitForm(request.POST, instance=produit)
        if form.is_valid():
            form.save()
            return redirect('detail_produit', pk=pk)
    else:
        form = ProduitForm(instance=produit)
    return render(request, 'produits/ajouter.html', {'form': form, 'modification': True})


def supprimer_produit(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    if request.method == 'POST':
        produit.delete()
        return redirect('liste_produits')
    return render(request, 'produits/supprimer.html', {'produit': produit})


class ProduitPagination(PageNumberPagination):
    page_size = 12
    page_size_query_param = 'page_size'
    max_page_size = 50


class ProduitFilter(FilterSet):
    prix_min = filters.NumberFilter(field_name='prix', lookup_expr='gte')
    prix_max = filters.NumberFilter(field_name='prix', lookup_expr='lte')

    class Meta:
        model = Produit
        fields = ['categorie', 'marque', 'ram', 'os', 'annee_sortie']


class ProduitListAPI(generics.ListAPIView):
    queryset = Produit.objects.all().order_by('-date_ajout')
    serializer_class = ProduitSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = ProduitFilter
    search_fields = ['nom', 'marque', 'processeur']
    ordering_fields = ['prix', 'annee_sortie']
    pagination_class = ProduitPagination


class ProduitDetailAPI(generics.RetrieveAPIView):
    queryset = Produit.objects.all()
    serializer_class = ProduitSerializer