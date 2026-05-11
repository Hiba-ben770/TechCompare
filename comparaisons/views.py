from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404

from .models import Comparaison
from .serializers import ComparaisonSerializer
from produits.models import Produit

class ComparaisonListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        comparaisons = Comparaison.objects.filter(utilisateur=request.user)
        serializer = ComparaisonSerializer(comparaisons, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ComparaisonSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(utilisateur=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ComparaisonDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        comparaison = get_object_or_404(Comparaison, pk=pk, utilisateur=request.user)
        serializer = ComparaisonSerializer(comparaison)
        return Response(serializer.data)

    def delete(self, request, pk):
        comparaison = get_object_or_404(Comparaison, pk=pk, utilisateur=request.user)
        comparaison.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class ComparaisonScoreAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        produits_ids = request.data.get('produits_ids', [])
        if len(produits_ids) < 2 or len(produits_ids) > 4:
            return Response({'error': 'Select 2-4 products'}, status=status.HTTP_400_BAD_REQUEST)

        produits = Produit.objects.filter(id__in=produits_ids)
        if len(produits) != len(produits_ids):
            return Response({'error': 'Invalid product IDs'}, status=status.HTTP_400_BAD_REQUEST)

        # Simple scoring algorithm
        scores = {}
        for produit in produits:
            score = 0
            # Performance (CPU, RAM, Storage)
            if produit.processeur:
                score += 20
            if produit.ram:
                score += produit.ram * 2
            if produit.stockage:
                score += produit.stockage // 10

            # Display
            if produit.ecran:
                score += 15

            # Battery
            if produit.batterie:
                score += produit.batterie // 100

            # Price (lower is better)
            if produit.prix:
                score += max(0, 50 - (produit.prix // 10))

            scores[produit.id] = score

        return Response({
            'produits': ProduitSerializer(produits, many=True).data,
            'scores': scores
        })
