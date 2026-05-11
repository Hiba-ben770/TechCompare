from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from produits.views import ProduitViewSet

router = DefaultRouter()
router.register('produits', ProduitViewSet, basename='produit')

urlpatterns = [
    path('admin/',             admin.site.urls),
    path('api/',               include(router.urls)),
    path('api/utilisateurs/',  include('utilisateurs.urls')),
    path('api/comparaisons/',  include('comparaisons.urls')),
    path('api/token/',         TokenObtainPairView.as_view()),
    path('api/token/refresh/', TokenRefreshView.as_view()),
]