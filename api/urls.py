from django.urls import path,include
from rest_framework.routers import DefaultRouter

from .views import Categoryviewsets

router = DefaultRouter()
router.register('categories', Categoryviewsets)

urlpatterns = [
    path('',include(router.urls)),
]
