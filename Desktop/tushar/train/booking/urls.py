from django.urls import path
from . import views

app_name = 'booking'

urlpatterns = [
    path('', views.landing, name='landing'),
    path('search/', views.search_trains, name='search'),
    path('results/', views.search_results, name='results'),
    path('train/<int:train_id>/seats/', views.seat_selection, name='seat_selection'),
    path('api/train/<int:train_id>/seats/', views.api_seat_layout, name='api_seat_layout'),
    path('api/seat/lock/', views.api_lock_seat, name='api_lock_seat'),
    path('api/create-order/', views.api_create_order, name='api_create_order'),
    path('book/', views.create_booking, name='create_booking'),
    path('booking/<int:booking_id>/ticket/', views.ticket_pdf, name='ticket_pdf'),
    path('history/', views.booking_history, name='booking_history'),
    path('cancel/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),
    path('accounts/register/', views.register_view, name='register'),
    path('accounts/profile/', views.user_profile, name='user_profile'),
]
