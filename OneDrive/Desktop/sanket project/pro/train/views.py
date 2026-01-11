from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.http import JsonResponse, HttpResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from .models import Train, Coach, Seat, Fare, Booking, Passenger, Route
from .forms import TrainSearchForm, PassengerFormSet
from django.db import transaction
from django.template.loader import render_to_string
from xhtml2pdf import pisa
from django.utils import timezone
import json
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import HttpResponseRedirect
from django.conf import settings
import razorpay
from .forms import UserProfileForm
from .models import UserProfile


def api_create_order(request):
    """Create Razorpay order for payment (placeholder for integration)."""
    if request.method != 'POST':
        return JsonResponse({'ok': False, 'message': 'POST required'})
    if not request.user.is_authenticated:
        return JsonResponse({'ok': False, 'message': 'Login required'})
    try:
        data = json.loads(request.body.decode('utf-8'))
        amount = data.get('amount')
        booking_id = data.get('booking_id')
        if not amount or not booking_id:
            return JsonResponse({'ok': False, 'message': 'Missing amount or booking_id'})
        booking = Booking.objects.get(pk=booking_id, user=request.user)
        # Initialize Razorpay client
        client = razorpay.Client(auth=(settings.RAZORPAY_KEY, settings.RAZORPAY_SECRET))
        order_data = {
            'amount': int(amount * 100),  # paise
            'currency': 'INR',
            'receipt': booking.pnr,
            'notes': {'booking_id': booking.id}
        }
        order = client.order.create(data=order_data)
        return JsonResponse({'ok': True, 'order_id': order['id'], 'key': settings.RAZORPAY_KEY})
    except Booking.DoesNotExist:
        return JsonResponse({'ok': False, 'message': 'Booking not found'})
    except Exception as e:
        return JsonResponse({'ok': False, 'message': str(e)})

def search_trains(request):
    form = TrainSearchForm(request.GET or None)
    return render(request, 'trains/search.html', {'form': form})


def search_results(request):
    form = TrainSearchForm(request.GET or None)
    trains = []
    if form.is_valid():
        src = form.cleaned_data['source']
        dst = form.cleaned_data['destination']
        date = form.cleaned_data['travel_date']
        cls = form.cleaned_data['class_type']
        routes = Route.objects.filter(source__icontains=src, destination__icontains=dst)
        trains = Train.objects.filter(route__in=routes)
        if cls:
            trains = trains.filter(coaches__class_type=cls).distinct()
    return render(request, 'trains/results.html', {'trains': trains, 'form': form})


@login_required
def seat_selection(request, train_id):
    train = get_object_or_404(Train, pk=train_id)
    return render(request, 'seats/seat_selection.html', {'train': train})


@login_required
def api_seat_layout(request, train_id):
    train = get_object_or_404(Train, pk=train_id)
    coaches = []
    for coach in train.coaches.all():
        # Get fare for this coach's class
        try:
            fare = Fare.objects.get(train=train, class_type=coach.class_type)
            price = float(fare.amount)
        except Fare.DoesNotExist:
            price = 0
        
        seats = []
        for seat in coach.seats.order_by('row_number'):
            seats.append({
                'id': seat.id,
                'seat_number': seat.seat_number,
                'row': seat.row_number,
                'berth': seat.berth_type,
                'status': seat.status,
                'locked_by': seat.locked_by.username if seat.locked_by else None,
                'price': price,
            })
        coaches.append({'id': coach.id, 'coach_number': coach.coach_number, 'class_type': coach.class_type, 'seats': seats})
    return JsonResponse({'train': train.name, 'coaches': coaches})


@login_required
@require_POST
def api_lock_seat(request):
    data = json.loads(request.body.decode('utf-8'))
    seat_id = data.get('seat_id')
    action = data.get('action')
    user = request.user
    seat = get_object_or_404(Seat, pk=seat_id)
    # simple concurrency protection
    if action == 'lock':
        if seat.status in ['B', 'L']:
            return JsonResponse({'ok': False, 'message': 'Seat not available'})
        seat.lock(user)
        return JsonResponse({'ok': True, 'status': seat.status})
    elif action == 'unlock':
        if seat.locked_by == user or seat.status == 'L':
            seat.release_lock()
            return JsonResponse({'ok': True})
        return JsonResponse({'ok': False, 'message': 'Cannot unlock'})
    else:
        return JsonResponse({'ok': False, 'message': 'Unknown action'})


@login_required
@transaction.atomic
def create_booking(request):
    if request.method == 'POST':
        # Support both JSON (AJAX) and standard form POST submissions
        seats = []
        passengers = []
        if request.content_type and 'application/json' in request.content_type:
            payload = json.loads(request.body.decode('utf-8'))
            train_id = payload.get('train_id')
            travel_date = payload.get('travel_date')
            seats = payload.get('seats', [])
            passengers = payload.get('passengers', [])
        else:
            # form POST
            train_id = request.POST.get('train_id')
            travel_date = request.POST.get('travel_date')
            seats = request.POST.getlist('seats')
            # collect passengers by index matching seats order
            for idx in range(len(seats)):
                name = request.POST.get(f"passenger_name_{idx}")
                age = request.POST.get(f"passenger_age_{idx}")
                gender = request.POST.get(f"passenger_gender_{idx}")
                passengers.append({'name': name, 'age': age, 'gender': gender})
        train = get_object_or_404(Train, pk=train_id)
        # calculate fare
        total = 0
        booking = Booking.objects.create(user=request.user, train=train, travel_date=travel_date, total_fare=0)
        for idx, seat_id in enumerate(seats):
            seat = Seat.objects.select_for_update().get(pk=seat_id)
            if seat.status == 'B':
                transaction.set_rollback(True)
                return JsonResponse({'ok': False, 'message': 'Seat already booked: ' + seat.seat_number})
            # mark booked
            seat.book(request.user)
            # fare lookup
            fare_obj = Fare.objects.filter(train=train, class_type=seat.class_type).first()
            fare = fare_obj.amount if fare_obj else 0
            total += fare
            p = passengers[idx]
            Passenger.objects.create(booking=booking, name=p.get('name'), age=p.get('age'), gender=p.get('gender'), seat=seat, fare=fare)
        booking.total_fare = total
        booking.save()
        # Prepare payment URL and respond differently for AJAX vs form posts
        payment_url = reverse('payments:start_payment', args=[booking.id, 'train'])
        if request.content_type and 'application/json' in request.content_type:
            return JsonResponse({'ok': True, 'booking_id': booking.id, 'pnr': booking.pnr, 'payment_url': payment_url})
        # Standard form POST -> redirect to payments flow
        return redirect('payments:start_payment', booking_id=booking.id, booking_type='train')
    return JsonResponse({'ok': False, 'message': 'Invalid'})


@login_required
def ticket_pdf(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id, user=request.user)
    html = render_to_string('ticket/ticket_pdf.html', {'booking': booking})
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="ticket_{booking.pnr}.pdf"'
    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('We had errors creating PDF')
    return response


@login_required
def booking_history(request):
    bookings = request.user.bookings.all().order_by('-created_at')
    return render(request, 'booking/booking_history.html', {'bookings': bookings})


@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id, user=request.user)
    # release seats
    for p in booking.passengers.all():
        seat = p.seat
        seat.release_lock()
        seat.status = 'A'
        seat.save()
    booking.status = 'CANCELLED'
    booking.save()
    return redirect('train:booking_history')


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('train:search')
    else:
        form = UserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})


@login_required
def user_profile(request):
    """Collect or update user's contact and ID information used for ticketing."""
    try:
        profile = request.user.profile
    except UserProfile.DoesNotExist:
        profile = None

    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=profile)
        if form.is_valid():
            up = form.save(commit=False)
            up.user = request.user
            up.save()
            # After saving profile, redirect to booking history or next step
            return redirect('train:booking_history')
    else:
        form = UserProfileForm(instance=profile)
    return render(request, 'accounts/user_info.html', {'form': form})


def landing(request):
    """Landing / Home page with hero CTA to search trains."""
    return render(request, 'index.html')
