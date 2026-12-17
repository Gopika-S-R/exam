from rest_framework import serializers
from django.contrib.auth.models import User
from employeeApp.models import LeaveRequest

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['username','password']

class LeaveSerializer(serializers.ModelSerializer):
    class Meta:
        model=LeaveRequest
        fields='__all__'
