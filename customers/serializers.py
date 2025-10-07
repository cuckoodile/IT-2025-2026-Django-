# Dependencies/ Libraries
from rest_framework.serializers import ModelSerializer

# Utils
from utils.formatter import format

# Models
from django.contrib.auth.models import User
from .models import Customer


class UserSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'password', 'first_name', 'last_name', 'email', 'date_joined']
        extra_kwargs = {
            'password': {'write_only': True},
            'date_joined': {'read_only': True}
        }

class CustomerSerializer(ModelSerializer):
    user = UserSerializer()

    class Meta:
        model = Customer
        fields = ['id', 'gender', 'birthday', 'age', 'user']
        extra_kwargs = {
            'age': {'read_only': True}
        }

    def create(self, validated_data):
        user_data = validated_data.pop('user')
        user_password = user_data.pop('password')

        user = User.objects.create(
            username = user_data['username'],
            email = user_data['email'],
            first_name = format(user_data['first_name']),
            last_name = format(user_data['last_name'])
        )

        user.set_password(user_password)
        user.save()

        customer = Customer.objects.create(user=user, **validated_data)

        return customer
    
    def update(self, instance, validated_data):
        # Update Customer fields
        instance.gender = validated_data.get('gender', instance.gender)
        instance.birthday = validated_data.get('birthday', instance.birthday)

        # Update nested User fields
        user_data = validated_data.get('user', {})
        if user_data:
            user = instance.user
            user.email = user_data.get('email', user.email)
            user.first_name = user_data.get('first_name', user.first_name)
            user.last_name = user_data.get('last_name', user.last_name)

            if 'password' in user_data:
                user.set_password(user_data['password'])

            user.save()

        instance.save()
        return instance