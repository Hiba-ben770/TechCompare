from rest_framework import serializers
from .models import Comparaison
from produits.serializers import ProduitSerializer

class ComparaisonSerializer(serializers.ModelSerializer):
    produits = ProduitSerializer(many=True, read_only=True)
    produits_ids = serializers.ListField(
        child=serializers.IntegerField(),
        write_only=True,
        required=True
    )

    class Meta:
        model = Comparaison
        fields = [
            'id',
            'utilisateur',
            'produits',
            'produits_ids',
            'nom',
            'date_creation',
        ]
        read_only_fields = ['utilisateur', 'date_creation']

    def create(self, validated_data):
        produits_ids = validated_data.pop('produits_ids')
        comparaison = Comparaison.objects.create(**validated_data)
        comparaison.produits.set(produits_ids)
        return comparaison

    def to_representation(self, instance):
        data = super().to_representation(instance)
        # Add scoring logic here if needed
        return data