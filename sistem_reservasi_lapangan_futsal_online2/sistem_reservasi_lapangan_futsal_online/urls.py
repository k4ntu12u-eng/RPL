"""
URL configuration for sistem_reservasi_lapangan_futsal_online project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from futsal import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # PELANGGAN
    path('pelanggan/', views.pelanggan_list),
    path('pelanggan/buat/', views.pelanggan_create),
    path('pelanggan/<int:id>/', views.pelanggan_detail),
    path('pelanggan/<int:id>/edit/', views.pelanggan_edit),
    path('pelanggan/<int:id>/hapus/', views.pelanggan_delete),

    # LAPANGAN
    path('lapangan/', views.lapangan_list),
    path('lapangan/buat/', views.lapangan_create),
    path('lapangan/<int:id>/', views.lapangan_detail),
    path('lapangan/<int:id>/edit/', views.lapangan_edit),
    path('lapangan/<int:id>/hapus/', views.lapangan_delete),

    # BOOKING
    path('booking/', views.booking_list),
    path('booking/buat/', views.booking_create),
    path('booking/<int:id>/', views.booking_detail),
    path('booking/<int:id>/edit/', views.booking_edit),
    path('booking/<int:id>/hapus/', views.booking_delete),

    # PEMBAYARAN
    path('pembayaran/', views.pembayaran_list),
    path('pembayaran/buat/', views.pembayaran_create),
    path('pembayaran/<int:id>/', views.pembayaran_detail),
    path('pembayaran/<int:id>/edit/', views.pembayaran_edit),
    path('pembayaran/<int:id>/hapus/', views.pembayaran_delete),

    # ADMIN
    path('admin-app/', views.admin_list),
    path('admin-app/<int:id>/', views.admin_detail),

    # PEMILIK
    path('pemilik/', views.pemilik_list),
    path('pemilik/<int:id>/', views.pemilik_detail),

    # LAPORAN TRANSAKSI
    path('laporan/', views.laporan_list),
    path('laporan/<int:id>/', views.laporan_detail),
]