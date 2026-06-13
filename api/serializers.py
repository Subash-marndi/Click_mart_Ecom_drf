from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()

class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta :
        model = User
        fields = ['id','email','Username','Password']

    def create(self,validated_data):
        user = User.objects.create_user(**validated_data)