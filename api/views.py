from django.shortcuts import render

# Create your views here.
from api.serializers import VehicleSerializer

from api.models import Vehicle

from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView


class VehicleListCreateview(CreateAPIView,ListAPIView):
    serializer_class = VehicleSerializer
    queryset = Vehicle.objects.all()

class VehicleRetrieveUpdateDestroyView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):
    serializer_class = VehicleSerializer
    queryset = Vehicle.objects.all()  
