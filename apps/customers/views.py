from rest_framework.viewsets import ReadOnlyModelViewSet

from apps.customers.models import Customer
from apps.customers.serializers import CustomerSerializer


class CustomerViewSet(ReadOnlyModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer