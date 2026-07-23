from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet
from .views import InventoryItemViewSet
from .views import SaleViewSet
from .views import CategoryViewSet
from . import views
from .views import OrderViewSet
from .views import daily_report
from .views import RegisterView, ProductListView



router = DefaultRouter()
router.register(r'products', ProductViewSet)
router.register(r'inventory', InventoryItemViewSet)
router.register(r'sales', SaleViewSet)
router.register(r'categories', CategoryViewSet)
router.register(r'orders', OrderViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('reports/today/', daily_report),
    path('register/', RegisterView.as_view(), name='register'),
]