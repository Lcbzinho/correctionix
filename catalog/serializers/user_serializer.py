from rest_framework import serializers
from catalog.models.user import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "id", "email", "username", "user_pass",
            "first_name", "last_name", "country", "state",
            "city", "postal_code", "address",
        ]
