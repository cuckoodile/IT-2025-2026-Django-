from rest_framework.serializers import (
    ModelSerializer,
    SerializerMethodField,
    PrimaryKeyRelatedField,
)

from .models import Product, Category


# Categories
class CategorySerializer(ModelSerializer):
    products = SerializerMethodField(read_only=True)

    class Meta:
        model = Category
        fields = ["id", "name", "description", "products"]

    def get_products(self, obj):
        products = obj.products.all()
        return ProductWithoutCategorySerializer(products, many=True).data


class CategoryWithoutProductsSerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "description"]


# Products
class ProductSerializer(ModelSerializer):
    category_name = PrimaryKeyRelatedField(
        queryset=Category.objects.all(), write_only=True
    )
    category = CategoryWithoutProductsSerializer(read_only=True)

    class Meta:
        model = Product
        fields = ["id", "name", "price", "category", "category_name"]

    def create(self, validated_data):
        category = validated_data.pop("category_name")
        if not isinstance(category, Category):
            category = Category.objects.get(id=category)
        product = Product.objects.create(category=category, **validated_data)
        return product


class ProductWithoutCategorySerializer(ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "name", "price"]
