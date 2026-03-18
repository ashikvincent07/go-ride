from rest_framework.serializers import ModelSerializer

from riders.models import User, Driver, Rides


class UserSerializer(ModelSerializer):

    class Meta:

        model = User
        fields = ['username', 'email', 'password', 'mobile_no', 'first_name', 'last_name']
        extra_kwargs = {'password':{'write_only':True}}

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)
    


class DriverSerializer(ModelSerializer):

    class Meta:

        model = Driver
        fields = "__all__"
        read_only_fields = ['current_lat', 'current_lng', 'user']



class RidesSerializer(ModelSerializer):

    class Meta:

        model = Rides
        fields = '__all__'
        read_only_fields = ['rider', 'status', 'created_at', 'updated_at']




