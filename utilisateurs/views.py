from django.contrib.auth import authenticate
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from produits.models import Produit
from produits.serializers import ProduitSerializer
from .models import Utilisateur
from .serializers import UtilisateurSerializer, RegisterSerializer, LoginSerializer


class RegisterAPIView(APIView):
    permission_classes = []

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            token, _ = Token.objects.get_or_create(user=user)
            return Response({
                'user': UtilisateurSerializer(user).data,
                'token': token.key,
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginAPIView(APIView):
    permission_classes = []

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            username = serializer.validated_data['username']
            password = serializer.validated_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                token, _ = Token.objects.get_or_create(user=user)
                return Response({
                    'user': UtilisateurSerializer(user).data,
                    'token': token.key,
                }, status=status.HTTP_200_OK)
            return Response({'detail': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProfileAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UtilisateurSerializer(request.user)
        return Response(serializer.data)


# ── Favoris ──────────────────────────────────────────

class FavorisAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """Liste tous les favoris de l utilisateur"""
        favoris = request.user.favoris.all()
        serializer = ProduitSerializer(favoris, many=True)
        return Response(serializer.data)


class ToggleFavoriAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, produit_id):
        """Ajoute ou retire un produit des favoris"""
        try:
            produit = Produit.objects.get(id=produit_id)
        except Produit.DoesNotExist:
            return Response(
                {'erreur': 'Produit introuvable'},
                status=status.HTTP_404_NOT_FOUND
            )

        if produit in request.user.favoris.all():
            request.user.favoris.remove(produit)
            return Response({
                'message': 'Retiré des favoris',
                'favori': False,
                'produit_id': produit_id
            })
        else:
            request.user.favoris.add(produit)
            return Response({
                'message': 'Ajouté aux favoris',
                'favori': True,
                'produit_id': produit_id
            })