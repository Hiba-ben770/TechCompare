from django.urls import path
from .views import (
    LoginAPIView,
    ProfileAPIView,
    RegisterAPIView,
    FavorisAPIView,
    ToggleFavoriAPIView,
)

urlpatterns = [
    path('register/',                RegisterAPIView.as_view(),    name='register'),
    path('login/',                   LoginAPIView.as_view(),       name='login'),
    path('profile/',                 ProfileAPIView.as_view(),     name='profile'),
    path('favoris/',                 FavorisAPIView.as_view(),     name='favoris'),
    path('favoris/<int:produit_id>/', ToggleFavoriAPIView.as_view(), name='toggle-favori'),
]