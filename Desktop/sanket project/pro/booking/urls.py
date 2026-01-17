from django.urls import path
from . import views

urlpatterns = [
    path("summary/<int:trip_id>/", views.booking_summary_view, name="booking_summary"),
    path("confirm/<int:trip_id>/", views.booking_confirm_view, name="booking_confirm"),
    path("history/", views.booking_history_view, name="booking_history"),
]
