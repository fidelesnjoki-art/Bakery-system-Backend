from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, InventoryItemViewSet, SaleViewSet, CategoryViewSet, OrderViewSet, ExpenseViewSet
from .views import daily_report, stats, RegisterView, ProductListView
from . import views

router = DefaultRouter()
router.register(r'products', ProductViewSet)
router.register(r'inventory', InventoryItemViewSet)
router.register(r'sales', SaleViewSet)
router.register(r'categories', CategoryViewSet)
router.register(r'orders', OrderViewSet)
router.register(r'expenses', ExpenseViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('reports/today/', daily_report),
    path('stats/', stats, name='stats'),
    path('register/', RegisterView.as_view(), name='register'),
]