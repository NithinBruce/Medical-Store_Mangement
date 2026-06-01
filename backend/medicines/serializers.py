from rest_framework import serializers
from .models import Medicine,Category

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']

class MedicineSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    is_low_stock = serializers.BooleanField(read_only=True)
    is_expired = serializers.BooleanField(read_only=True)

    class Meta:
        model = Medicine
        fields = [
            'id', 'name', 'category', 'category_name',
            'price', 'stock', 'expiry_date', 'description',
            'low_stock_threshold', 'is_low_stock', 'is_expired',
            'created_at', 'updated_at'
        ]