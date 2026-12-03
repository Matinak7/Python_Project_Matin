from rest_framework import serializers
from products.models import Products







class ProductsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Products
        fields = '__all__'

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                'Price must be greater than zero.'
            )
        return value

    def validate_count(self, value):
        if value < 0:
            raise serializers.ValidationError(
                'Count cannot be negative.'
            )
        return value


class ProductsSerializerV3(ProductsSerializer):
    pass