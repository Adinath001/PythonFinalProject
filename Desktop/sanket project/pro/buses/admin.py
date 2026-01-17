from django.contrib import admin
from .models import Route, Bus, Trip

@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = ("source_city", "destination_city")

@admin.register(Bus)
class BusAdmin(admin.ModelAdmin):
    list_display = ("name", "number", "bus_type", "total_seats", "route")

@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = ("bus", "journey_date", "departure_time", "arrival_time")
