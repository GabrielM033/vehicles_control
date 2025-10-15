from django.urls import path
from .views import area_customer

urlpatterns = [
    path('customer/', area_customer, name='area_customer')
]
