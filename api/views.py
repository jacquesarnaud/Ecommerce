from django.shortcuts import render
from rest_framework import viewsets


from .models import Category
from .serializer import Categoryserializer

# Create your views here.


class Categoryviewsets(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class= Categoryserializer