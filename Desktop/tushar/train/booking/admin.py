from django.contrib import admin
from .models import Route, Train, Coach, Seat, Fare, Booking, Passenger
from .models import UserProfile

@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = ('source', 'destination')

@admin.register(Train)
class TrainAdmin(admin.ModelAdmin):
    list_display = ('number', 'name', 'route')
    list_filter = ('route',)

@admin.register(Coach)
class CoachAdmin(admin.ModelAdmin):
    list_display = ('train', 'coach_number', 'class_type', 'capacity')
    list_filter = ('class_type',)

@admin.register(Seat)
class SeatAdmin(admin.ModelAdmin):
    list_display = ('coach', 'seat_number', 'row_number', 'berth_type', 'class_type', 'status')
    list_filter = ('class_type', 'status', 'berth_type')
    search_fields = ('seat_number',)

@admin.register(Fare)
class FareAdmin(admin.ModelAdmin):
    list_display = ('train', 'class_type', 'amount')

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('pnr', 'user', 'train', 'travel_date', 'total_fare', 'status')
    search_fields = ('pnr', 'user__username')

@admin.register(Passenger)
class PassengerAdmin(admin.ModelAdmin):
    list_display = ('name', 'booking', 'seat', 'fare')


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'id_type', 'id_number')
    search_fields = ('user__username', 'phone', 'id_number')
