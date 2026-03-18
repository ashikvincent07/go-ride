from rest_framework import serializers

from riders.models import User, Driver, Rides


class UserSerializer(serializers.ModelSerializer):

    class Meta:

        model = User
        fields = ['username', 'email', 'password', 'mobile_no', 'first_name', 'last_name']
        extra_kwargs = {'password':{'write_only':True}}

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)
    


class DriverSerializer(serializers.ModelSerializer):

    class Meta:

        model = Driver
        fields = "__all__"
        read_only_fields = ['current_lat', 'current_lng', 'user']



class RidesSerializer(serializers.ModelSerializer):

    class Meta:

        model = Rides
        fields = '__all__'
        read_only_fields = ['rider', 'status', 'created_at', 'updated_at']


class RideStatusUpdateSerializer(serializers.Serializer):

    status = serializers.ChoiceField(choices=Rides.RideStatus.choices)

    def validate_status(self, value):
        return value.lower()
    


class UpdateLocationSerializer(serializers.Serializer):

    lat = serializers.FloatField()

    lng = serializers.FloatField()

    def validate_lat(self, value):
        if value < -90 or value > 90:
            raise serializers.ValidationError("Latitude must be between -90 and 90")
        
        return value

    def validate_lng(self, value):
        
        if value < -180 or value > 180:
            raise serializers.ValidationError("Longitude must be between -180 and 180")
        
        return value




