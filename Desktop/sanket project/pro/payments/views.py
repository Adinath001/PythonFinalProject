from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from booking.models import Bus_Booking
from .models import Payment

@login_required(login_url='/accounts/signin/') 
def payment_view(request, booking_id):
    booking = get_object_or_404(Bus_Booking, id=booking_id)
    if request.method == "POST":
        # simulate successful payment
        payment, created = Payment.objects.get_or_create(booking=booking)
        booking.status = "BOOKED"
        booking.save()
        return render(request, "payment_success.html", {"booking": booking})
    return render(request, "payment.html", {"booking": booking})
