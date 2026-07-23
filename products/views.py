from django.shortcuts import render
from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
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
from .models import Order
from .serializers import OrderSerializer



class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAdminUser] 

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

class OrderViewSet(viewsets.ModelViewSet): 
    queryset = Order.objects.all().order_by('-created_at')
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated] 
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['status', 'created_at']


@api_view(['GET'])
@permission_classes([IsAdminUser]) # Only manager can see reports
def daily_report(request):
    today = timezone.now().date()
    orders_today = Order.objects.filter(created_at__date=today, status='Paid')
    
    total_sales = orders_today.aggregate(total=Sum('total_amount'))['total'] or 0
    total_orders = orders_today.count()
    
    data = {
        'date': today,
        'total_sales': total_sales,
        'total_orders': total_orders,
    }
    return Response(data)