from rest_framework.routers import DefaultRouter
from .views import ProduitViewSet

router = DefaultRouter()
router.register('', ProduitViewSet, basename='produit')

urlpatterns = router.urls