from rest_framework.viewsets import ReadOnlyModelViewSet
from drf_spectacular.utils import extend_schema_view, extend_schema

from apps.catalog.models import Category, Product
from apps.catalog.serializers import (
    CategorySerializer,
    ProductSerializer,
)


@extend_schema_view(
    list=extend_schema(
        operation_id="catalog_categories_list",
        summary="Список категорий",
        description="Возвращает список всех категорий каталога.",
    ),
    retrieve=extend_schema(
        operation_id="catalog_categories_retrieve",
        summary="Карточка категории",
        description="Возвращает данные категории по её идентификатору.",
    ),
)
class CategoryViewSet(ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


@extend_schema_view(
    list=extend_schema(
        operation_id="catalog_products_list",
        summary="Список товаров",
        description="Возвращает список всех товаров каталога.",
    ),
    retrieve=extend_schema(
        operation_id="catalog_products_retrieve",
        summary="Карточка товара",
        description="Возвращает данные товара по его идентификатору.",
    ),
)
class ProductViewSet(ReadOnlyModelViewSet):
    queryset = Product.objects.select_related("category").all()
    serializer_class = ProductSerializer
