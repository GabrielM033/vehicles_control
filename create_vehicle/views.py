from django.shortcuts import render
from .services import CreateVehicles


def create_100_vehicle(request):

    if request.method == 'POST':

        button_select = request.POST.get('button')

        if button_select == 'crate':

            number_vehicles = 100
            cars_created = CreateVehicles()
            response = cars_created.create_cars(number_vehicles)

            return render(request, 'create_vehicle.html', {'return_vehicle': response})

        elif button_select == 'clear':

            return render(request, 'create_vehicle.html')

    return render(request, 'create_vehicle.html')
