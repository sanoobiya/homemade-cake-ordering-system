from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, IsAdminUser

from cakes.models import Cake
from cakes.serializers import CakeSerializer

# Create your views here.

# View all available cakes
class CakeListView(generics.ListAPIView):

    queryset = Cake.objects.filter(is_available=True)

    serializer_class = CakeSerializer


# View single cake details
class CakeDetailView(generics.RetrieveAPIView):

    queryset = Cake.objects.filter(is_available=True)

    serializer_class = CakeSerializer


# Admin can add cake
class CakeCreateView(generics.CreateAPIView):

    queryset = Cake.objects.all()

    serializer_class = CakeSerializer

    permission_classes = [IsAuthenticated, IsAdminUser]


# Admin can update cake
class CakeUpdateView(generics.UpdateAPIView):

    queryset = Cake.objects.all()

    serializer_class = CakeSerializer

    permission_classes = [IsAuthenticated, IsAdminUser]


# Admin can delete cake
class CakeDeleteView(generics.DestroyAPIView):

    queryset = Cake.objects.all()

    serializer_class = CakeSerializer

    permission_classes = [IsAuthenticated, IsAdminUser]
