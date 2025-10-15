from .models import VehiclesModel


class Vehicles:

    def __init__(self, mark, model, year, motorization, fuel, color, mileage, number_ports, transmission, value):

        self.mark = mark
        self.model = model
        self.year = year
        self.motorization = motorization
        self.fuel = fuel
        self.color = color
        self.mileage = mileage
        self.number_ports = number_ports
        self.transmission = transmission
        self.value = value

    def __create_car(self):

        try:

            response_create = VehiclesModel.objects.create(mark=self.mark, model=self.model, year=self.year,
                                                           motorization=self.motorization, fuel=self.fuel,
                                                           color=self.color, mileage=self.mileage,
                                                           number_ports=self.number_ports,
                                                           transmission=self.transmission, value=self.value)
            response_create.save()

            return (f'Veículo com as seguintes características: Marca: {self.mark}, Modelo: {self.model}, '
                    f'Ano: {self.year}, Motorização: {self.motorization}, Combustível: {self.fuel}, '
                    f'Cor: {self.color}, Quilometragem: {self.mileage}, Portas: {self.number_ports}, '
                    f'Transmissão: {self.transmission}, Valor: {self.value}, foi criado com sucesso!')

        except Exception as e:
            return e

    def get_create_car(self):

        return self.__create_car()
