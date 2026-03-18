from rest_framework.routers import DefaultRouter
from riders.views import UserViewSet, RidesViewSet, DriverViewSet

router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'drivers', DriverViewSet, basename='driver')
router.register(r'rides', RidesViewSet, basename='ride')