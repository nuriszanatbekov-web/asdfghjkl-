from rest_framework.routers import DefaultRouter
from .views import PhoneViewSet


router = DefaultRouter()
router.register(r'products', PhoneViewSet, basename='phones')

urlpatterns = router.urls