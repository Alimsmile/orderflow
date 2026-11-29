from rest_framework.routers import DefaultRouter

from apps.catalog.views import CategoryViewSet, ProductViewSet


router = DefaultRouter()

router.register("categories", CategoryViewSet)
router.register("products", ProductViewSet)

urlpatterns = router.urls