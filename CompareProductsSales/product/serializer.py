from rest_framework import serializers


class ProductSerializer(serializers.Serializer):
    product = serializers.CharField(max_length=100)

    def validate_product(self,value):
        if value.isdigit():
            raise serializers.ValidationError("Please enter a valid product name")
        return value