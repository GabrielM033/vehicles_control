from django.db import models


class VehiclesModel(models.Model):

    date = models.DateTimeField(auto_now=True, blank=False, null=False)
    mark = models.CharField(max_length=60, blank=False, null=False)
    model = models.CharField(max_length=60, blank=False, null=False)
    year = models.IntegerField(blank=False, null=False)
    motorization = models.FloatField(blank=False, null=False)
    fuel = models.CharField(max_length=20, blank=False, null=False)
    color = models.CharField(max_length=30, blank=False, null=False)
    mileage = models.IntegerField(blank=False, null=False)
    number_ports = models.IntegerField(blank=False, null=False)
    transmission = models.CharField(max_length=15, blank=False, null=False)
    value = models.CharField(max_length=15, blank=False, null=False)
