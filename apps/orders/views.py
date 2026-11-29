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
        return (
            OrderItem.objects
            .filter(order_id=self.kwargs["id"])
            .select_related("product", "product__category")
        )