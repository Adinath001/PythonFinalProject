from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
import io
from django.contrib.auth.decorators import login_required

from .models import Flight, Booking


# Public pages
def home(request):
    return render(request, "home.html")

def about(request):
    return render(request, "about.html")

def feedback(request):
    return render(request, "feedback.html")

def contact(request):
    return render(request, "contact.html")


# ---------------- FLIGHT LIST ----------------
@login_required(login_url='/accounts/signin/')  # redirect to signin if not logged in
def flight_list(request):
    flights = Flight.objects.all()
    return render(request, "flight_list.html", {"list": flights})


# ---------------- SEARCH FLIGHTS ----------------
@login_required(login_url='/accounts/signin/')
def search_flights(request):
    from_city = request.GET.get('from_city', '').strip()
    to_city = request.GET.get('to_city', '').strip()
    date = request.GET.get('date', '').strip()

    flights = Flight.objects.all()
    if from_city:
        flights = flights.filter(departure_city__icontains=from_city)
    if to_city:
        flights = flights.filter(arrival_city__icontains=to_city)
    if date:
        flights = flights.filter(departure_date=date)

    return render(request, 'search_flights.html', {'flights': flights})

# ---------------- BOOK FLIGHT ----------------
@login_required(login_url='/accounts/signin/')
def book_flight(request, id):
    flight = get_object_or_404(Flight, id=id)

    if flight.Total_Seat <= 0:
        return redirect("flight_list")

    if request.method == "POST":
        passenger_name = request.POST.get("passenger_name")

        booking = Booking.objects.create(
            flight=flight,
            passenger_name=passenger_name,
            amount=flight.price,
            status="Pending"
        )

        return redirect("payment_success", booking_id=booking.id)

    return render(request, "book_flight.html", {"flight": flight})

# ---------------- PAYMENT SUCCESS ----------------
@login_required(login_url='/accounts/signin/')
def payment_success(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)

    if booking.status != "Success":
        booking.payment_id = "TEST_PAY_123456"
        booking.status = "Success"
        booking.save()

        flight = booking.flight
        flight.Total_Seat -= 1
        flight.save()

    return render(request, "success.html", {"booking": booking})

# ---------------- DOWNLOAD TICKET PDF ----------------
@login_required(login_url='/accounts/signin/')
def download_ticket(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    flight = booking.flight

    template = get_template("ticket.html")
    html = template.render({
        'passenger': booking.passenger_name,
        'airline': flight.airline_name,
        'from_city': flight.departure_city,
        'to_city': flight.arrival_city,
        'date': flight.departure_date,
        'duration': flight.duration,
        'price': flight.price,
        'booking_id': booking.id,
        'payment_id': booking.payment_id,
    })

    buffer = io.BytesIO()
    pisa.CreatePDF(html, dest=buffer)
    buffer.seek(0)

    response = HttpResponse(buffer, content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="ticket_{booking.id}.pdf"'
    return response
