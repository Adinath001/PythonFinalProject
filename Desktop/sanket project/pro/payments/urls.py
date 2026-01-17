from django.urls import path
from . import views

urlpatterns = [
    path("pay/<int:booking_id>/", views.payment_view, name="payment"),
]
