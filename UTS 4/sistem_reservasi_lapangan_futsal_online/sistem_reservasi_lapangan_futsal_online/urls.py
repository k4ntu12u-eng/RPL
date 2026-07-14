from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Django Admin
    path('admin/', admin.site.urls),

    # Aplikasi Futsal
    path('', include('futsal.urls')),
]