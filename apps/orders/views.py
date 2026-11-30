from django.shortcuts import get_object_or_404

from rest_framework.viewsets import ReadOnlyModelViewSet
from rest_framework.generics import ListAPIView

from apps.orders.models import Order, OrderItem
from apps.orders.serializers import (
    OrderSerializer,
    OrderItemSerializer,
)


class OrderViewSet(ReadOnlyModelViewSet):
    queryset = Order.objects.select_related("customer").all()
    serializer_class = OrderSerializer


class OrderItemListView(ListAPIView):
    serializer_class = OrderItemSerializer

    def get_queryset(self):
        order_id = self.kwargs["id"]

        get_object_or_404(Order, id=order_id)

        return (
            OrderItem.objects
            .filter(order_id=order_id)
            .select_related("product", "product__category")
        )