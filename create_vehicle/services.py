from base.core import Vehicles
from faker import Faker
from mimesis import Transport

transport = Transport()
fake = Faker()


class CreateVehicles:

    def create_cars(self, number):

        vehicles_created = []

        for vehicle in range(number):

            motorization = ['1.0', '1.4', '1.6', '2.0', '3.0']
            fuel = ['Gasolina', 'Álcool', 'Diesel', 'Elétrico', 'Flex']
            transmission = ['Manual', 'Automática']
            value = fake.pyfloat(min_value=30000, max_value=200000, right_digits=2)

            vehicle_current = {
                "mark": transport.car(),
                "model": transport.car(),
                "year": fake.pyint(2009, 2025),
                "motorization": fake.random_element(motorization),
                "fuel": fake.random_element(fuel),
                "color": fake.color_name(),
                "mileage": fake.pyint(0, 300000),
                "number_ports": fake.pyint(2, 4),
                "transmission": fake.random_element(transmission),
                "value": f"R${value:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')
            }

            request = Vehicles(vehicle_current['mark'], vehicle_current['model'], vehicle_current['year'],
                               vehicle_current['motorization'], vehicle_current['fuel'], vehicle_current['color'],
                               vehicle_current['mileage'], vehicle_current['number_ports'],
                               vehicle_current['transmission'], vehicle_current['value'])

            response = request.get_create_car()
            vehicles_created.append(response)

        return vehicles_created
