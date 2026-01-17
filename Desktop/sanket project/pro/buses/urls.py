from django.urls import path
from . import views
from buses.views import home1
urlpatterns = [
    path('', home1, name='home1'),
    path("search/", views.bus_search_view, name="bus_search"),
    path("list/", views.bus_list_view, name="bus_list"),
    path("seat-selection/<int:trip_id>/", views.seat_selection_view, name="seat_selection"),
]
