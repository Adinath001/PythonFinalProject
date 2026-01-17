from django.contrib import admin
from .models import Bus_Booking

@admin.register(Bus_Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "trip", "seat_numbers", "status", "created_at")
    list_filter = ("status", "trip__journey_date")
