from django.shortcuts import render, get_object_or_404
from .models import Route, Bus, Trip
from .forms import BusSearchForm
from booking.models import Bus_Booking
from django.contrib.auth.decorators import login_required

@login_required(login_url='/accounts/signin/') 
def home1(request):
    form = BusSearchForm()
    return render(request, "home1.html", {"form": form})

@login_required(login_url='/accounts/signin/') 
def bus_search_view(request):
    form = BusSearchForm(request.GET or None)
    trips = []
    if form.is_valid():
        source = form.cleaned_data["source_city"]
        dest = form.cleaned_data["destination_city"]
        date = form.cleaned_data["journey_date"]
        trips = Trip.objects.filter(
            bus__route__source_city__iexact=source,
            bus__route__destination_city__iexact=dest,
            journey_date=date
        )
    return render(request, "bus_list.html", {"form": form, "trips": trips})
@login_required(login_url='/accounts/signin/') 
def bus_list_view(request):
    trips = Trip.objects.all()
    form = BusSearchForm()
    return render(request, "bus_list.html", {"form": form, "trips": trips})

@login_required(login_url='/accounts/signin/') 
def seat_selection_view(request, trip_id):
    trip = get_object_or_404(Trip, id=trip_id)
    existing_bookings = Booking.objects.filter(trip=trip, status="BOOKED")
    booked_seats = []
    for b in existing_bookings:
        booked_seats.extend(b.seat_numbers.split(","))
    booked_seats = [s.strip() for s in booked_seats if s.strip()]

    total_seats = trip.bus.total_seats
    seat_numbers = list(range(1, total_seats + 1))

    return render(
        request,
        "seat_selection.html",
        {
            "trip": trip,
            "seat_numbers": seat_numbers,
            "booked_seats": booked_seats,
        },
    )
