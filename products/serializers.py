from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .models import Product, InventoryItem, Sale, Category, Order, OrderItem, Expense


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token['is_staff'] = user.is_staff
        token['username'] = user.username
        return token


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class InventoryItemSerializer(serializers.ModelSerializer):
    is_low_stock = serializers.ReadOnlyField()
    class Meta:
        model = InventoryItem
        fields = '__all__'

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class SaleSerializer(serializers.ModelSerializer):
    product_name = serializers.ReadOnlyField(source='product.name')
    class Meta:
        model = Sale
        fields = ['id', 'product', 'product_name', 'quantity_sold', 'payment_method', 'total_price', 'sold_at']
        read_only_fields = ['total_price', 'sold_at']

class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expense
        fields = '__all__'

class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.ReadOnlyField(source='product.name')
    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'product_name', 'quantity', 'unit_price', 'total_price']
        read_only_fields = ['total_price']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)
    class Meta:
        model = Order
        fields = ['id', 'customer_name', 'customer_phone', 'created_at', 'total_amount', 'status', 'items']
        read_only_fields = ['total_amount', 'created_at']

    def create(self, validated_data):
        items_data = validated_data.pop('items')
        # Validate stock before creating anything
        for item_data in items_data:
            product = item_data['product']
            if product.stock < item_data['quantity']:
                raise serializers.ValidationError(
                    f"Not enough stock for {product.name}. Available: {product.stock}, Requested: {item_data['quantity']}"
                )
        order = Order.objects.create(**validated_data)
        total = 0
        for item_data in items_data:
            product = item_data['product']
            item = OrderItem.objects.create(order=order, **item_data)
            total += item.total_price
            # Auto-create a Sale record for tracking
            Sale.objects.create(
                product=product,
                quantity_sold=item_data['quantity'],
                total_price=item.total_price,
                unit=product.unit,
            )
            product.stock -= item_data['quantity']
            product.save()
        order.total_amount = total
        order.save()
        return order

