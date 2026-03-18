from rest_framework.viewsets import ModelViewSet
from rest_framework import permissions
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.views import APIView
from rest_framework.response import Response

from django.db import transaction

from riders.models import User, Rides, Driver
from riders.serializers import UserSerializer, RidesSerializer, DriverSerializer, RideStatusUpdateSerializer, UpdateLocationSerializer



class UserViewSet(ModelViewSet):

    queryset = User.objects.all()

    serializer_class = UserSerializer

    permission_classes = [permissions.AllowAny]
    
    http_method_names = ['post']


class DriverViewSet(ModelViewSet):

    serializer_class = DriverSerializer

    authentication_classes = [JWTAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        
        return Driver.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):

        return serializer.save(user=self.request.user)



class RidesViewSet(ModelViewSet):

    serializer_class = RidesSerializer

    authentication_classes = [JWTAuthentication]

    permission_classes = [permissions.IsAuthenticated]
    
    http_method_names = ['post', 'get']


    def get_queryset(self):

        return Rides.objects.filter(rider=self.request.user)


    def perform_create(self, serializer):

        return serializer.save(rider=self.request.user)
    


class RideStatusUpdateAPIView(APIView):

    authentication_classes = [JWTAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def patch(self, request, ride_id):

        try:
            with transaction.atomic():
                ride = Rides.objects.select_for_update().get(id=ride_id)
        except Rides.DoesNotExist:
            return Response({"error": "Ride not found"}, status=404)

        serializer = RideStatusUpdateSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=400)

        new_status = serializer.validated_data['status']
        
        user = request.user

        if not new_status:
            return Response({"error": "Status is required"}, status=400)

        # can't accept own ride
        if new_status == 'accepted' and user == ride.rider:
            return Response({"error": "Cannot accept your own ride"}, status=400)

        # DRIVER side logic
        if new_status == 'accepted':
            if not hasattr(user, 'driver'):
                return Response({"error": "Only drivers can accept"}, status=403)

            if ride.driver is not None:
                return Response({"error": "Ride already accepted"}, status=400)

            ride.driver = user.driver

        # Permission
        if user == ride.rider:
            allowed_actions = ['cancelled']
        elif hasattr(user, 'driver') and ride.driver == user.driver:
            allowed_actions = ['accepted', 'started', 'completed', 'cancelled']
        else:
            return Response({"error": "Not authorized"}, status=403)

        if new_status not in allowed_actions:
            return Response({"error": "Invalid action"}, status=400)

        # transitions
        valid_transitions = {
            'requested': ['accepted', 'cancelled'],
            'accepted': ['started', 'cancelled'],
            'started': ['completed'],
            'completed': [],
            'cancelled': []
        }

        if new_status not in valid_transitions[ride.status]:

            return Response(
                {"error": f"Cannot change from {ride.status} to {new_status}"},
                status=400
            )

        ride.status = new_status

        ride.save()

        return Response({"message": "Status updated successfully","ride_id": ride.id, "new_status": ride.status}, status=200)
    


class UpdateLocationAPIView(APIView):

    authentication_classes = [JWTAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def patch(self, request, ride_id):

        ride = Rides.objects.get(id=ride_id)

        if ride.driver != request.user.driver:

            return Response({"error": "Not authorized"}, status=403)

        serializer = UpdateLocationSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=400)

        ride.current_lat = serializer.validated_data['lat']
        
        ride.current_lng = serializer.validated_data['lng']

        ride.save()

        return Response({"message": "Location updated"})