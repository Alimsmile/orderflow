from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import ExcelImportView, ImportBatchViewSet


app_name = "imports"

router = DefaultRouter()
router.register("", ImportBatchViewSet, basename="import-batch")

urlpatterns = [
    path("upload/", ExcelImportView.as_view(), name="upload"),
    path("", include(router.urls)),
]