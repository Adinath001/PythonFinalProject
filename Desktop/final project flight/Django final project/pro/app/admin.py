from django.contrib import admin
from .models import Flight, Booking

@admin.register(Flight)
class FlightAdmin(admin.ModelAdmin):
    list_display = (
        'airline_name',
        'departure_city',
        'arrival_city',
        'departure_date',
        'price',
        'Total_Seat'
    )
    search_fields = ('airline_name', 'departure_city', 'arrival_city')


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'flight',
        'amount',
        'status',
        'payment_id',
        'created_at'
    )
    list_filter = ('status',)
