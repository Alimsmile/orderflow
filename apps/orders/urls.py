from django.urls import include, path
from rest_framework.routers import SimpleRouter

from .views import OrderViewSet, OrderItemListView


router = SimpleRouter()
router.register("", OrderViewSet, basename="order")

urlpatterns = [
    path(
        "<int:id>/items/",
        OrderItemListView.as_view(),
        name="order-items",
    ),
    path("", include(router.urls)),
]