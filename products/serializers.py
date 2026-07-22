from rest_framework import serializers
from .models import Product
from .models import InventoryItem
from .models import Sale
from .models import Category

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class InventoryItemSerializer(serializers.ModelSerializer):
    is_low_stock = serializers.ReadOnlyField()
    class Meta:
        model = InventoryItem
        fields = '__all__'

class SaleSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)

    class Meta:
        model = Sale
        fields = '__all__'
        read_only_fields = ['total_price', 'sale_date', 'product_name']

class RecipeIngredientSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    ingredient_name = serializers.CharField(source='ingredient.name', read_only=True)
    
    class Meta:
        # model = RecipeIngredient
        fields = ['id', 'product', 'product_name', 'ingredient', 'ingredient_name', 'quantity_required']


class CategorySerializer(serializers.ModelSerializer):
    class Meta: model = Category; fields = '__all__'

class SaleSerializer(serializers.ModelSerializer):
    product_name = serializers.ReadOnlyField(source='product.name')
    class Meta: 
        model = Sale
        fields = ['id', 'product', 'product_name', 'quantity_sold', 'payment_method', 'total_price', 'sold_at']
        read_only_fields = ['total_price', 'sold_at']