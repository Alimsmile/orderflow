from django.contrib import admin
from django.urls import include, path

from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
)


v1_patterns = [
    path(
        "imports/",
        include(("apps.imports.urls", "imports"), namespace="imports"),
    ),
    path(
        "catalog/",
        include(("apps.catalog.urls", "catalog"), namespace="catalog"),
    ),
    path(
        "customers/",
        include(("apps.customers.urls", "customers"), namespace="customers"),
    ),
    path(
        "orders/",
        include(("apps.orders.urls", "orders"), namespace="orders"),
    ),
    path(
        "analytics/",
        include(("apps.analytics.urls", "analytics"), namespace="analytics"),
    ),
]

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/v1/", include((v1_patterns, "v1"), namespace="v1")),

    # Swagger UI
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
]
