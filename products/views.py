from django.shortcuts import render
from rest_framework import viewsets
from .models import Product
from .serializers import ProductSerializer
from .models import InventoryItem
from .serializers import InventoryItemSerializer
from .models import Sale
from .serializers import SaleSerializer
from .models import Category
from .serializers import CategorySerializer
from django.db.models import Sum
from .models import Sale, Expense
from django.utils import timezone
from datetime import timedelta


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class InventoryItemViewSet(viewsets.ModelViewSet):
    queryset = InventoryItem.objects.all()
    serializer_class = InventoryItemSerializer

class SaleViewSet(viewsets.ModelViewSet):
    queryset = Sale.objects.all().order_by('-sold_at')
    serializer_class = SaleSerializer

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

def dashboard(request):
    today = timezone.now().date()
    week_ago = today - timedelta(days=7)
    
    # Use .get() with default 0 to handle when there are no sales/expenses yet
    total_sales = Sale.objects.filter(sold_at__date__gte=week_ago).aggregate(total=Sum('total_price'))['total'] or 0
    total_expenses = Expense.objects.filter(date__gte=week_ago).aggregate(total=Sum('amount'))['total'] or 0
    profit = total_sales - total_expenses
    
    context = {
        'total_sales': total_sales,
        'total_expenses': total_expenses,
        'profit': profit,
        'period': 'This Week'
    }
    return render(request, 'products/dashboard.html', context)