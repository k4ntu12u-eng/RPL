"""
URL configuration for sistem_pendaftaran_mahasiswa project.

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
from pendaftaran import views 

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Halaman Beranda Utama
    path('', views.home_view, name='home'),
    
    # ================= 1. MODUL PELANGGAN =================
    path('pelanggan/', views.pelanggan_view, name='pelanggan_index'),
    path('pelanggan/tambah/', views.tambah_pelanggan_view, name='tambah_pelanggan'),
    path('pelanggan/detail/<int:id>/', views.detail_pelanggan_view, name='detail_pelanggan'),
    path('pelanggan/edit/<int:id>/', views.edit_pelanggan_view, name='edit_pelanggan'),
    path('pelanggan/hapus/<int:id>/', views.hapus_pelanggan_view, name='hapus_pelanggan'),
    
    # ================= 2. MODUL LAPANGAN =================
    path('lapangan/', views.lapangan_view, name='lapangan_index'),
    path('lapangan/tambah/', views.tambah_lapangan_view, name='tambah_lapangan'),
    path('lapangan/detail/<int:id>/', views.detail_lapangan_view, name='detail_lapangan'),
    path('lapangan/edit/<int:id>/', views.edit_lapangan_view, name='edit_lapangan'),
    path('lapangan/hapus/<int:id>/', views.hapus_lapangan_view, name='hapus_lapangan'),
    
    # ================= 3. MODUL BOOKING LAPANGAN =================
    path('booking/', views.booking_view, name='booking_index'), 
    path('booking/tambah/', views.tambah_booking_view, name='tambah_booking'),
    path('booking/detail/<int:id>/', views.detail_booking_view, name='detail_booking'),
    path('booking/edit/<int:id>/', views.edit_booking_view, name='edit_booking'),
    path('booking/hapus/<int:id>/', views.hapus_booking_view, name='hapus_booking'),

    # ================= 4. MODUL ADMIN PANEL =================
    path('admin-panel/', views.admin_view, name='admin_panel'),
    path('admin-panel/tambah/', views.tambah_admin_view, name='tambah_admin'),
    path('admin-panel/detail/<int:id>/', views.detail_admin_view, name='detail_admin'),
    path('admin-panel/edit/<int:id>/', views.edit_admin_view, name='edit_admin'),
    path('admin-panel/hapus/<int:id>/', views.hapus_admin_view, name='hapus_admin'),

    # ================= 5. MODUL PEMBAYARAN =================
    path('pembayaran/', views.pembayaran_view, name='pembayaran_index'),
    path('pembayaran/tambah/', views.tambah_pembayaran_view, name='tambah_pembayaran'),
    path('pembayaran/detail/<int:id>/', views.detail_pembayaran_view, name='detail_pembayaran'),
    path('pembayaran/edit/<int:id>/', views.edit_pembayaran_view, name='edit_pembayaran'),
    path('pembayaran/hapus/<int:id>/', views.hapus_pembayaran_view, name='hapus_pembayaran'),

   # ================= 6. MODUL PEMILIK LAPANGAN =================
    path('pemilik-lapangan/', views.pemilik_view, name='pemilik_lapangan_index'),
    path('pemilik-lapangan/tambah/', views.tambah_pemilik_view, name='tambah_pemilik'),
    path('pemilik-lapangan/tambah/', views.tambah_pemilik_view, name='tambah_pemilik'),
    path('pemilik-lapangan/detail/<int:id>/', views.detail_pemilik_view, name='detail_pemilik'),
    path('pemilik-lapangan/edit/<int:id>/', views.edit_pemilik_view, name='edit_pemilik'),
    path('pemilik-lapangan/hapus/<int:id>/', views.hapus_pemilik_view, name='hapus_pemilik'),

    # ================= 7. MODUL LAPORAN TRANSAKSI =================
    path('laporan-transaksi/', views.laporan_view, name='laporan_transaksi_index'),
    path('laporan-transaksi/tambah/', views.tambah_laporan_view, name='tambah_laporan'),
    path('laporan-transaksi/detail/<int:id>/', views.detail_laporan_view, name='detail_laporan'),
    path('laporan-transaksi/edit/<int:id>/', views.edit_laporan_view, name='edit_laporan'),
    path('laporan-transaksi/hapus/<int:id>/', views.hapus_laporan_view, name='hapus_laporan'),
]