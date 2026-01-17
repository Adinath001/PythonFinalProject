from django.contrib import admin

from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),   # admin route
    path('', include('app.urls')),        # your main app
    path('accounts/', include('accounts.urls')),  # auth app
]