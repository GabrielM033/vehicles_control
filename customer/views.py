from django.shortcuts import render
from base.models import VehiclesModel
import secrets


def area_customer(request):

    if request.method == 'POST':

        button_select = request.POST.get('button')
        load_view = VehiclesModel.objects.all()

        if button_select == 'send':

            model_select = request.POST.get('model_car')
            year_select = request.POST.get('area_year')
            value_select = request.POST.get('area_value')

            return_search = []
            response_db = VehiclesModel.objects.filter(model=model_select, year__lte=year_select,
                                                       value__lte=value_select)

            for response in response_db:
                return_search.append(f'Marca: {response.mark}, Modelo: {response.model}, Ano: {response.year}, '
                                     f'Motorização: {response.motorization}, Combustível: {response.fuel}, '
                                     f'Cor: {response.color}, Quilometragem: {response.mileage}, '
                                     f'Portas: {response.number_ports}, Transmissão: {response.transmission}, '
                                     f'Valor: {response.value} ')

            if return_search:
                return render(request, 'customer_area.html', {'return_data': return_search,
                                                              'model_select': load_view, 'values': load_view,
                                                              'year_select': load_view})

            else:

                return render(request, 'customer_area.html', {'return_data': 'Não há nenhum veículo'
                                                                             ' que atenda a todos esses critérios.',
                                                              'model_select': load_view, 'values': load_view,
                                                              'year_select': load_view})

        elif button_select == 'clear':

            return render(request, 'customer_area.html', {'model_select': load_view,
                                                          'values': load_view, 'year_select': load_view})

    load_view = VehiclesModel.objects.all()
    return render(request, 'customer_area.html', {'model_select': load_view, 'values': load_view,
                                                  'year_select': load_view})



