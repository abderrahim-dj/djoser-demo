from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()

class customerUserSerializer(serializers.ModelSerializer):
  class Meta:
    model = User
    fields = ( 'id', 'email', 'username', 'is_active', 'is_staff', 'is_superuser', )
