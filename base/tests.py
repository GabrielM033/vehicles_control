from django.test import TestCase
from .models import VehiclesModel
from .core import Vehicles

import django
import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'VehiclesControl.settings')
django.setup()


class TestVheicle(TestCase):

    def test_create_car(self):

        response = Vehicles('Chevrolet', 'Prisma', 2015, '1.4', 'Flex', 'Preto',
                            '90.000', 4, 'Automático', 'R$25.000,00')

        teste = response.get_create_car()
        print(teste)


        # Verificar se o veículo foi criado temporariamente no DB.
        response2 = VehiclesModel.objects.get(id=1)
        print(response2)

