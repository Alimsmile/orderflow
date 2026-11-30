from rest_framework.viewsets import ReadOnlyModelViewSet
from drf_spectacular.utils import extend_schema, extend_schema_view

from apps.customers.models import Customer
from apps.customers.serializers import CustomerSerializer


@extend_schema_view(
    list=extend_schema(
        operation_id="customers_list",
        summary="Список клиентов",
        description="Возвращает список всех клиентов.",
    ),
    retrieve=extend_schema(
        operation_id="customers_retrieve",
        summary="Карточка клиента",
        description="Возвращает данные клиента по его идентификатору.",
    ),
)
class CustomerViewSet(ReadOnlyModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
