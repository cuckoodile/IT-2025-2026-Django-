from django.shortcuts import render
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView, ListAPIView
from rest_framework.response import Response
from rest_framework import status
from django_filters.rest_framework import DjangoFilterBackend

from core.paginations import SamplePagination

from .models import Profile
from .serializers import ProfileSerializer

# Create your views here.

class ProfileListCreateAPIView(ListCreateAPIView):
    queryset = Profile.objects.filter(user__is_active=True)
    serializer_class = ProfileSerializer
    pagination_class = SamplePagination

    def get_queryset(self):
        queryset = super().get_queryset()

        first_name = self.request.query_params.get('first_name')

        if first_name is not None:
            queryset = queryset.filter(user__first_name = first_name)
        return queryset

class DeletedProfileListAPIView(ListAPIView):
    queryset = Profile.objects.filter(user__is_active=False)
    serializer_class = ProfileSerializer

class ProfileRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Profile.objects.filter(user__is_active=True)
    serializer_class = ProfileSerializer

    def destroy(self):
        instance = self.get_object()
        instance.user.is_active = False
        instance.user.save()

        return Response(
            {'message': f'User {instance.user.username} is deleted'},
            status=status.HTTP_200_OK
        )