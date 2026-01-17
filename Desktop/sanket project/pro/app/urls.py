from django.urls import path
from django.contrib import admin 
from . import views

urlpatterns = [
   
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('feedback/', views.feedback, name='feedback'),
    path('contact/', views.contact, name='contact'),
    path('flight_list/', views.flight_list, name='flight_list'),
    path('search_flights/', views.search_flights, name='search_flights'),
    path('book/<int:id>/', views.book_flight, name='book_flight'),
    path('payment_success/<int:booking_id>/', views.payment_success, name='payment_success'),
    path('download_ticket/<int:booking_id>/', views.download_ticket, name='download_ticket'),
]

