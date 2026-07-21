from rest_framework import serializers
from .models import Product
from .models import InventoryItem

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class InventoryItemSerializer(serializers.ModelSerializer):
    is_low_stock = serializers.ReadOnlyField()
    class Meta:
        model = InventoryItem
        fields = '__all__'