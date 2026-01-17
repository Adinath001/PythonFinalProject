from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.urls import reverse
import uuid
from django.contrib.auth.models import User

CLASS_CHOICES = [
    ('SL', 'Sleeper'),
    ('3A', '3AC'),
    ('2A', '2AC'),
    ('1A', '1AC'),
]

BERTH_CHOICES = [
    ('LB', 'Lower Berth'),
    ('MB', 'Middle Berth'),
    ('UB', 'Upper Berth'),
    ('SL', 'Side Lower'),
    ('SU', 'Side Upper'),
]

SEAT_STATUS = [
    ('A', 'Available'),
    ('S', 'Selected'),
    ('B', 'Booked'),
    ('L', 'Locked'),
]


class Route(models.Model):
    source = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.source} → {self.destination}"


class Train(models.Model):
    number = models.CharField(max_length=10)
    name = models.CharField(max_length=200)
    route = models.ForeignKey(Route, on_delete=models.CASCADE)
    travel_time = models.DurationField(null=True, blank=True)
    image = models.ImageField(upload_to='trains/', null=True, blank=True)

    def __str__(self):
        return f"{self.number} - {self.name}"


class Coach(models.Model):
    train = models.ForeignKey(Train, on_delete=models.CASCADE, related_name='coaches')
    coach_number = models.CharField(max_length=10)
    class_type = models.CharField(max_length=3, choices=CLASS_CHOICES)
    capacity = models.PositiveIntegerField(default=72)

    def __str__(self):
        return f"{self.train.number} {self.coach_number} ({self.class_type})"


class Seat(models.Model):
    coach = models.ForeignKey(Coach, on_delete=models.CASCADE, related_name='seats')
    seat_number = models.CharField(max_length=10)
    row_number = models.PositiveSmallIntegerField()
    berth_type = models.CharField(max_length=2, choices=BERTH_CHOICES)
    class_type = models.CharField(max_length=3, choices=CLASS_CHOICES)
    status = models.CharField(max_length=1, choices=SEAT_STATUS, default='A')

    locked_by = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    locked_at = models.DateTimeField(null=True, blank=True)

    def lock(self, user):
        # simple locking mechanism; caller should check status
        self.status = 'L'
        self.locked_by = user
        self.locked_at = timezone.now()
        self.save(update_fields=['status', 'locked_by', 'locked_at'])

    def release_lock(self):
        self.status = 'A'
        self.locked_by = None
        self.locked_at = None
        self.save(update_fields=['status', 'locked_by', 'locked_at'])

    def book(self, user):
        self.status = 'B'
        self.locked_by = user
        self.locked_at = timezone.now()
        self.save(update_fields=['status', 'locked_by', 'locked_at'])

    def __str__(self):
        return f"{self.coach} Seat {self.seat_number} ({self.get_berth_type_display()})"


class Fare(models.Model):
    train = models.ForeignKey(Train, on_delete=models.CASCADE)
    class_type = models.CharField(max_length=3, choices=CLASS_CHOICES)
    amount = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"{self.train} {self.get_class_type_display()} - {self.amount}"


class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    train = models.ForeignKey(Train, on_delete=models.CASCADE)
    travel_date = models.DateField()
    pnr = models.CharField(max_length=20, unique=True, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    total_fare = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=10, default='CONFIRMED')

    def save(self, *args, **kwargs):
        if not self.pnr:
            self.pnr = self.generate_pnr()
        super().save(*args, **kwargs)

    def generate_pnr(self):
        # simple PNR: TRAINNUM-YYYYMMDD-XXXX
        date_str = timezone.now().strftime('%Y%m%d')
        short = uuid.uuid4().hex[:6].upper()
        return f"PNR{date_str}{short}"

    def __str__(self):
        return f"{self.pnr} - {self.user} - {self.train}"


class Passenger(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='passengers')
    name = models.CharField(max_length=200)
    age = models.PositiveSmallIntegerField()
    gender = models.CharField(max_length=10)
    seat = models.ForeignKey(Seat, on_delete=models.PROTECT)
    fare = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"{self.name} ({self.seat})"


class UserProfile(models.Model):
    """Store additional user contact/ID info used for ticketing and notifications."""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    id_type = models.CharField(max_length=50, blank=True, null=True, help_text='e.g., Aadhar, Passport, Voter ID')
    id_number = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"Profile: {self.user.username}"
