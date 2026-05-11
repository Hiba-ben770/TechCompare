from django.urls import path
from .views import (
    ComparaisonListCreateAPIView,
    ComparaisonDetailAPIView,
    ComparaisonScoreAPIView,
)

urlpatterns = [
    path('',          ComparaisonListCreateAPIView.as_view(), name='comparaison-list'),
    path('<int:pk>/', ComparaisonDetailAPIView.as_view(),     name='comparaison-detail'),
    path('score/',    ComparaisonScoreAPIView.as_view(),      name='comparaison-score'),
]