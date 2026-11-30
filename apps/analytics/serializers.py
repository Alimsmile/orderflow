from rest_framework import serializers


class SummarySerializer(serializers.Serializer):
    total_orders = serializers.IntegerField()
    total_customers = serializers.IntegerField()
    total_products = serializers.IntegerField()
    total_amount = serializers.DecimalField(
        max_digits=20,
        decimal_places=2,
    )
    total_quantity = serializers.IntegerField()


class TopProductSerializer(serializers.Serializer):
    product_id = serializers.IntegerField()
    product_sku = serializers.CharField()
    product_name = serializers.CharField()
    total_quantity = serializers.IntegerField()
    total_amount = serializers.DecimalField(
        max_digits=20,
        decimal_places=2,
    )


class TopProductsResponseSerializer(serializers.Serializer):
    count = serializers.IntegerField()
    results = TopProductSerializer(many=True)


class CategoryReportSerializer(serializers.Serializer):
    category_id = serializers.IntegerField()
    category_name = serializers.CharField()
    total_quantity = serializers.IntegerField()
    total_amount = serializers.DecimalField(
        max_digits=20,
        decimal_places=2,
    )
    total_products = serializers.IntegerField()


class CategoryReportResponseSerializer(serializers.Serializer):
    results = CategoryReportSerializer(many=True)