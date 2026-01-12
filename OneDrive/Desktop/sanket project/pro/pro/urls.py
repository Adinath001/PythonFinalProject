from django.contrib import admin

from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),   # admin route
    path('', include('app.urls')),        # your main app
    path('accounts/', include('accounts.urls')),  # auth app
    path("buses/", include("buses.urls")),
    path("booking/", include("booking.urls")),
    path("payments/", include("payments.urls")),
    # NOTE: removed duplicate singular include 'payment/' to avoid namespace warnings
    
]


