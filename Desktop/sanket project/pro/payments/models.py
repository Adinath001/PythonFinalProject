from django.db import models
from booking.models import Bus_Booking

class Payment(models.Model):
    PAYMENT_STATUS_CHOICES = [
        ("SUCCESS", "Success"),
        ("FAILED", "Failed"),
    ]

    booking = models.OneToOneField(Bus_Booking, on_delete=models.CASCADE)
    payment_type = models.CharField(max_length=50, default="Dummy")
    status = models.CharField(max_length=10, choices=PAYMENT_STATUS_CHOICES, default="SUCCESS")
    transaction_id = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment for Booking #{self.booking.id}"
