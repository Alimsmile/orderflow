from rest_framework import status
from rest_framework.generics import GenericAPIView
from rest_framework.response import Response

from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiTypes

from . import services
from .serializers import (
    CategoryReportResponseSerializer,
    SummarySerializer,
    TopProductsResponseSerializer,
)


class SummaryView(GenericAPIView):
    serializer_class = SummarySerializer

    @extend_schema(
        operation_id="analytics_summary",
        summary="Сводная аналитика",
        description="Возвращает общие показатели по заказам, клиентам и товарам.",
        responses=SummarySerializer,
    )
    def get(self, request):
        data = services.get_summary()

        serializer = self.get_serializer(data)

        return Response(serializer.data)


@extend_schema(
    operation_id="analytics_top_products",
    summary="Самые продаваемые товары",
    description="Возвращает товары с наибольшим количеством продаж.",
    parameters=[
        OpenApiParameter(
            name="limit",
            type=OpenApiTypes.INT,
            location=OpenApiParameter.QUERY,
            required=False,
            default=10,
            description="Количество товаров в выборке. Допустимый диапазон: от 1 до 100.",
        ),
    ],
)
class TopProductsView(GenericAPIView):
    serializer_class = TopProductsResponseSerializer

    def get(self, request):
        try:
            limit = int(request.query_params.get("limit", 10))
        except (TypeError, ValueError):
            return Response(
                {"detail": "Параметр limit должен быть целым числом."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if not 1 <= limit <= 100:
            return Response(
                {"detail": "Параметр limit должен быть от 1 до 100."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        data = services.get_top_products(limit)

        serializer = self.get_serializer({
            "count": len(data),
            "results": data,
        })

        return Response(serializer.data)


class CategoryReportView(GenericAPIView):
    serializer_class = CategoryReportResponseSerializer

    @extend_schema(
        operation_id="analytics_categories_report",
        summary="Отчёт по категориям",
        description="Возвращает агрегированные показатели продаж по категориям.",
        responses=CategoryReportResponseSerializer,
    )
    def get(self, request):
        data = services.get_category_report()

        serializer = self.get_serializer({
            "results": data,
        })

        return Response(serializer.data)
