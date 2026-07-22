from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet
from .views import InventoryItemViewSet
from .views import SaleViewSet
from .views import CategoryViewSet
from . import views



router = DefaultRouter()
router.register(r'products', ProductViewSet)
router.register(r'inventory', InventoryItemViewSet)
router.register(r'sales', SaleViewSet)
router.register(r'categories', CategoryViewSet)
urlpatterns = [
    path('', include(router.urls)),
]
urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
]