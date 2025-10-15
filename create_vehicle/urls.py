from django.urls import path
from .views import create_100_vehicle

urlpatterns = [
    path('create100car/', create_100_vehicle, name='create_100_vehicle')
]
