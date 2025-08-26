from rest_framework import serializers
from .models import allowedusers

class AllowedUsersSerializer(serializers.ModelSerializer):
    class Meta:
        model = allowedusers
        fields = '__all__'

