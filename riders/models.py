from django.db import models

from phonenumber_field.modelfields import PhoneNumberField

from django.contrib.auth.models import AbstractUser




class User(AbstractUser):

    email = models.EmailField(unique=True)

    mobile_no = PhoneNumberField(unique=True)



class Driver(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='driver')

    is_available = models.BooleanField(default=True)

    current_lat = models.FloatField(null=True, blank=True)

    current_lng = models.FloatField(null=True, blank=True)

    vehicle_number = models.CharField(max_length=50)

    def __str__(self):
        return self.user.username



class Rides(models.Model):

    class RideStatus(models.TextChoices):

        REQUESTED = 'requested', 'Requested'
        ACCEPTED = 'accepted', 'Accepted'
        STARTED = 'started', 'Started'
        COMPLETED = 'completed', 'Completed'
        CANCELLED = 'cancelled', 'Cancelled'

    rider = models.ForeignKey(User, on_delete=models.CASCADE, related_name='rides_requested')

    driver = models.ForeignKey(Driver, on_delete=models.SET_NULL, null=True, blank=True, related_name='rides_driven')

    pickup_location = models.CharField(max_length=255)

    dropoff_location = models.CharField(max_length=255)

    status = models.CharField(max_length=20, choices=RideStatus.choices, default=RideStatus.REQUESTED)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Ride {self.id} - {self.status}"

