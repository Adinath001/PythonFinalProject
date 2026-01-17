from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Booking
from django.core.mail import send_mail
from django.conf import settings

# Email/SMS notification hooks after booking creation

@receiver(post_save, sender=Booking)
def booking_created(sender, instance, created, **kwargs):
    """
    Post-save signal: Send confirmation email/SMS after booking is created.
    Customize with actual email/SMS logic.
    """
    if created:
        send_booking_notification.delay(instance.id) if hasattr(send_booking_notification, 'delay') else send_booking_confirmation(instance)

def send_booking_confirmation(booking):
    """
    Send booking confirmation email and SMS.
    Customize this function with actual implementation.
    """
    user = booking.user
    pnr = booking.pnr
    
    # Email notification (optional)
    try:
        subject = f"Booking Confirmation - PNR {pnr}"
        message = f"""
Dear {user.first_name or user.username},

Your train ticket has been booked successfully!

PNR: {pnr}
Train: {booking.train.name} ({booking.train.number})
Date: {booking.travel_date}
Total Fare: ₹{booking.total_fare}

Download your ticket here: http://yourdomain/booking/{booking.id}/ticket/

Thank you for using RailwayTicketBooking!
        """
        send_mail(
            subject,
            message,
            settings.EMAIL_HOST_USER,
            [user.email],
            fail_silently=True
        )
    except Exception as e:
        print(f"Email send failed: {e}")
    
    # SMS notification (optional - uncomment with Twilio or AWS SNS)
    # try:
    #     send_sms_notification(user.phone, f"Booking confirmed! PNR: {pnr}")
    # except Exception as e:
    #     print(f"SMS send failed: {e}")

