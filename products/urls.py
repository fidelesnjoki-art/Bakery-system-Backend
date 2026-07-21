from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet
from .views import InventoryItemViewSet
from .views import SaleViewSet
from .views import RecipeIngredientViewSet

router = DefaultRouter()
router.register(r'products', ProductViewSet)
router.register(r'inventory', InventoryItemViewSet)
router.register(r'sales', SaleViewSet)
router.register(r'recipe', RecipeIngredientViewSet)
urlpatterns = [
    path('', include(router.urls)),
]