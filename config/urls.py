from django.contrib import admin
from django.urls import include, path

from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
)


urlpatterns = [
    path("admin/", admin.site.urls),

    # API v1
    path(
        "api/v1/imports/",
        include(("apps.imports.urls", "imports"), namespace="v1"),
    ),
    path(
        "api/v1/catalog/",
        include(("apps.catalog.urls", "catalog"), namespace="v1"),
    ),
    path(
        "api/v1/customers/",
        include(("apps.customers.urls", "customers"), namespace="v1"),
    ),
    path(
        "api/v1/orders/",
        include(("apps.orders.urls", "orders"), namespace="v1"),
    ),
    path(
        "api/v1/analytics/",
        include(("apps.analytics.urls", "analytics"), namespace="v1"),
    ),

    # Swagger UI
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
]