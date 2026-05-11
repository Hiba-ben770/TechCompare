from rest_framework import viewsets, filters
from .models import Produit
from .serializers import ProduitSerializer

class ProduitViewSet(viewsets.ModelViewSet):
    queryset = Produit.objects.all()
    serializer_class = ProduitSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['marque', 'modele', 'os']
    ordering_fields = ['prix', 'ram', 'date_ajout']

    def get_queryset(self):
        qs = Produit.objects.all()
        categorie = self.request.query_params.get('categorie')
        marque = self.request.query_params.get('marque')
        ram = self.request.query_params.get('ram')
        prix_max = self.request.query_params.get('prix_max')

        if categorie:
            qs = qs.filter(categorie=categorie)
        if marque:
            qs = qs.filter(marque__icontains=marque)
        if ram:
            qs = qs.filter(ram__gte=ram)
        if prix_max:
            qs = qs.filter(prix__lte=prix_max)

        return qs