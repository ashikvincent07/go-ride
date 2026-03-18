from django.urls import path, include

from riders.router import router
from riders.views import RideStatusUpdateAPIView, UpdateLocationAPIView

from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


urlpatterns = [
    path('', include(router.urls)),
    path('auth/login/', TokenObtainPairView.as_view(), name='login'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('rides/<int:ride_id>/status/', RideStatusUpdateAPIView.as_view()),
    path('rides/<int:ride_id>/livelocation/', UpdateLocationAPIView.as_view()),
]