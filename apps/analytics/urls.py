from django.urls import path

from .views import (
    CategoryReportView,
    SummaryView,
    TopProductsView,
)


app_name = "analytics"

urlpatterns = [
    path("summary/", SummaryView.as_view(), name="summary"),
    path("top-products/", TopProductsView.as_view(), name="top-products"),
    path("categories/", CategoryReportView.as_view(), name="categories"),
]