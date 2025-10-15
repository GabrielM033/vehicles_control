from django.test import TestCase
from .services import CreateVehicles

import django
import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'VehiclesControl.settings')
django.setup()


class TestCreate(TestCase):

    def test_create(self):

        number_vehicles = 2
        request = CreateVehicles()
        response = request.create_cars(number_vehicles)

        print(response)
