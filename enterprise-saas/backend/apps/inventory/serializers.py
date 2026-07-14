from rest_framework import serializers
from .models import Category, Product

class CategorySerializer(serializers.ModelSerializer):
    class Meta: model = Category; fields = ["id", "name", "created_at", "updated_at"]

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "name", "sku", "barcode", "category", "cost_price", "selling_price", "quantity", "reorder_level", "is_active", "created_at", "updated_at"]
        read_only_fields = ["quantity"]

    def validate(self, attrs):
        category = attrs.get("category")
        if category and category.tenant_id != self.context["request"].tenant.id:
            raise serializers.ValidationError({"category": "Invalid category."})
        return attrs
