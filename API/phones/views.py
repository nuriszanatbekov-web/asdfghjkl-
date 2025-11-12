from django.shortcuts import render
from .models import Phone
from .serializers import PhoneSerializer
from rest_framework import viewsets



class PhonesViewSet(viewsets.ModelViewSet):
    queryset = Phone.objects.all()
    serializer_class = PhoneSerializer

