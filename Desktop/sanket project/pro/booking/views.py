from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from buses.models import Trip
from .forms import BookingForm
from .models import Bus_Booking   # ✅ correct model


@login_required(login_url='/accounts/signin/')
def booking_summary_view(request, trip_id):
    trip = get_object_or_404(Trip, id=trip_id)

    selected_seats = request.GET.get("seats", "")
    seat_list = [s for s in selected_seats.split(",") if s]

    total_amount = len(seat_list) * float(trip.bus.ticket_price)

    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = Bus_Booking.objects.create(   # ✅ FIXED
                user=request.user,
                trip=trip,
                passenger_name=form.cleaned_data["passenger_name"],
                passenger_age=form.cleaned_data["passenger_age"],
                passenger_gender=form.cleaned_data["passenger_gender"],
                seat_numbers=form.cleaned_data["selected_seats"],
                total_amount=total_amount,
                status="BOOKED"
            )

            messages.success(request, "Booking created. Proceed to payment.")
            return redirect("payment", booking_id=booking.id)

    else:
        form = BookingForm(initial={"selected_seats": selected_seats})

    return render(
        request,
        "booking_summary.html",
        {
            "trip": trip,
            "seat_list": seat_list,
            "total_amount": total_amount,
            "form": form,
        },
    )


@login_required(login_url='/accounts/signin/')
def booking_confirm_view(request, trip_id):
    # Optional view
    return redirect("booking_history")


@login_required(login_url='/accounts/signin/')
def booking_history_view(request):
    bookings = Bus_Booking.objects.filter(   # ✅ FIXED
        user=request.user
    ).order_by("-created_at")

    return render(
        request,
        "booking_history.html",
        {"bookings": bookings}
    )
