from rest_framework.serializers import ModelSerializer

from django.contrib.auth.models import User
from .models import *


class UserSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'password', 'email', 'first_name', 'last_name', 'date_joined']
        extra_kwargs = {
            'password': {'write_only': True},
            'date_joined': {'read_only': True},
        }

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        if password is not None:
            instance.set_password(password)

        instance.save()

        return instance

class ProfileSerializer(ModelSerializer):
    user = UserSerializer()

    class Meta:
        model = Profile
        fields = ['id', 'middle_name', 'img', 'user']

    def create(self, validated_data):
        user_data = validated_data.pop('user')

        new_user = User.objects.create_user(
            username = user_data.get('username'),
            password = user_data.get('password'),
            email = user_data.get('email'),
            first_name = user_data.get('first_name'),
            last_name = user_data.get('last_name'),
        )

        new_profile = Profile.objects.create(
            user = new_user, **validated_data
        )

        return new_profile
    
    def update(self, instance, validated_data):

        user_data = validated_data.pop('user', None)

        if user_data:
            user_serializer = UserSerializer(instance.user, data=user_data, partial=True)

            if user_serializer.is_valid(raise_exception=True):
                user_serializer.save()

        instance.save()
        return instance