from django.shortcuts import get_object_or_404

from rest_framework.viewsets import ReadOnlyModelViewSet
from rest_framework.generics import ListAPIView
from drf_spectacular.utils import extend_schema, extend_schema_view

from apps.orders.models import Order, OrderItem
from apps.orders.serializers import (
    OrderSerializer,
    OrderItemSerializer,
)


@extend_schema_view(
    list=extend_schema(
        operation_id="orders_list",
        summary="Список заказов",
        description="Возвращает список всех заказов.",
    ),
    retrieve=extend_schema(
        operation_id="orders_retrieve",
        summary="Карточка заказа",
        description="Возвращает данные заказа по его идентификатору.",
    ),
)
class OrderViewSet(ReadOnlyModelViewSet):
    queryset = Order.objects.select_related("customer").all()
    serializer_class = OrderSerializer


class OrderItemListView(ListAPIView):
    @extend_schema(
        operation_id="orders_items_list",
        summary="Позиции заказа",
        description="Возвращает список товарных позиций указанного заказа.",
    )
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    serializer_class = OrderItemSerializer

    def get_queryset(self):
        order_id = self.kwargs["id"]

        get_object_or_404(Order, id=order_id)

        return (
            OrderItem.objects
            .filter(order_id=order_id)
            .select_related("product", "product__category")
        )