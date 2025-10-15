from django.shortcuts import render, redirect


def index_view(request):

    if request.method == 'GET':

        if 'endpoint_create_vehicles' in request.GET:
            return redirect('create_100_vehicle')

        elif 'endpoint_area_customer' in request.GET:
            return redirect('area_customer')

    return render(request, 'index.html')

