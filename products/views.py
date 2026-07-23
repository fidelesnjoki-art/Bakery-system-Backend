from django.shortcuts import render
from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny
from rest_framework.decorators import api_view, permission_classes, action
from rest_framework.response import Response
from django.contrib.auth.models import User
from rest_framework.views import APIView
from django.db.models import Sum
from django.utils import timezone
from datetime import timedelta

from .models import Product, InventoryItem, Sale, Category, Order, Expense
from .serializers import (
    ProductSerializer, InventoryItemSerializer, SaleSerializer,
    CategorySerializer, OrderSerializer, ExpenseSerializer
)



class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]
        return [IsAuthenticated()]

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
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['status', 'created_at']

    from rest_framework.decorators import action
    @action(detail=False, methods=['get'], url_path='my_orders')
    def my_orders(self, request):
        orders = Order.objects.filter(customer_name=request.user.username).order_by('-created_at')
        serializer = self.get_serializer(orders, many=True)
        return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAdminUser]) 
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

class ProductListView(APIView):
    permission_classes = [AllowAny]
    
    def get(self, request):
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)


class ExpenseViewSet(viewsets.ModelViewSet):
    queryset = Expense.objects.all().order_by('-date')
    serializer_class = ExpenseSerializer
    permission_classes = [IsAdminUser]


@api_view(['GET'])
@permission_classes([IsAdminUser])
def stats(request):
    today = timezone.now().date()
    month_start = today.replace(day=1)

    total_sales = Sale.objects.filter(sold_at__date__gte=month_start).aggregate(total=Sum('total_price'))['total'] or 0
    total_expenses = Expense.objects.filter(date__gte=month_start).aggregate(total=Sum('amount'))['total'] or 0
    total_orders = Order.objects.filter(created_at__date__gte=month_start).count()
    pending_orders = Order.objects.filter(status='Pending').count()
    profit = float(total_sales) - float(total_expenses)

    return Response({
        'period': 'This Month',
        'total_sales': total_sales,
        'total_expenses': total_expenses,
        'profit': profit,
        'total_orders': total_orders,
        'pending_orders': pending_orders,
    })


class RegisterView(APIView):
    permission_classes = [AllowAny]
    
    def post(self, request):
        username = request.data.get('username')
        email = request.data.get('email')
        password = request.data.get('password')
        
        if not username or not email or not password:
            return Response({'error': 'All fields are required'}, status=400)
            
        if User.objects.filter(username=username).exists():
            return Response({'error': 'Username already taken'}, status=400)
            
        if User.objects.filter(email=email).exists():
            return Response({'error': 'Email already taken'}, status=400)
        
        user = User.objects.create_user(username=username, email=email, password=password)
        return Response({'message': 'User created successfully'}, status=201)