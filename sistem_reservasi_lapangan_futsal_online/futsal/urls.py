from django.urls import path
from . import views

urlpatterns = [

    # ==========================================
    # HOME
    # ==========================================
    path('', views.index, name='index'),

    # ==========================================
    # PELANGGAN
    # ==========================================
    path('pelanggan/', views.pelanggan_view, name='pelanggan'),
    path('pelanggan/tambah/', views.pelanggan_tambah, name='pelanggan_tambah'),
    path('pelanggan/<int:id>/', views.pelanggan_detail, name='pelanggan_detail'),
    path('pelanggan/<int:id>/edit/', views.pelanggan_edit, name='pelanggan_edit'),
    path('pelanggan/<int:id>/hapus/', views.pelanggan_hapus, name='pelanggan_hapus'),

    # ==========================================
    # LAPANGAN
    # ==========================================
    path('lapangan/', views.lapangan_view, name='lapangan'),
    path('lapangan/tambah/', views.lapangan_tambah, name='lapangan_tambah'),
    path('lapangan/<int:id>/', views.lapangan_detail, name='lapangan_detail'),
    path('lapangan/<int:id>/edit/', views.lapangan_edit, name='lapangan_edit'),
    path('lapangan/<int:id>/hapus/', views.lapangan_hapus, name='lapangan_hapus'),

    # ==========================================
    # BOOKING
    # ==========================================
    path('booking/', views.booking_view, name='booking'),
    path('booking/tambah/', views.booking_tambah, name='booking_tambah'),
    path('booking/<int:id>/', views.booking_detail, name='booking_detail'),
    path('booking/<int:id>/edit/', views.booking_edit, name='booking_edit'),
    path('booking/<int:id>/hapus/', views.booking_hapus, name='booking_hapus'),

    # ==========================================
    # ADMIN
    # ==========================================
    path('data-admin/', views.admin_view, name='admin'),
    path('data-admin/tambah/', views.admin_tambah, name='admin_tambah'),
    path('data-admin/<int:id>/', views.admin_detail, name='admin_detail'),
    path('data-admin/<int:id>/edit/', views.admin_edit, name='admin_edit'),
    path('data-admin/<int:id>/hapus/', views.admin_hapus, name='admin_hapus'),
    # ==========================================
    # PEMBAYARAN
    # ==========================================
    path('pembayaran/', views.pembayaran_view, name='pembayaran'),
    path('pembayaran/tambah/', views.pembayaran_tambah, name='pembayaran_tambah'),
    path('pembayaran/<int:id>/', views.pembayaran_detail, name='pembayaran_detail'),
    path('pembayaran/<int:id>/edit/', views.pembayaran_edit, name='pembayaran_edit'),
    path('pembayaran/<int:id>/hapus/', views.pembayaran_hapus, name='pembayaran_hapus'),


      # Ambil harga otomatis dari booking
    path(
    'ambil-harga/<int:id>/',
    views.ambil_harga,
    name='ambil_harga'
),
    # ==========================================
    # PEMILIK LAPANGAN
    # ==========================================
    path('pemilik/', views.pemilik_view, name='pemilik'),
    path('pemilik/tambah/', views.pemilik_tambah, name='pemilik_tambah'),
    path('pemilik/<int:id>/', views.pemilik_detail, name='pemilik_detail'),
    path('pemilik/<int:id>/edit/', views.pemilik_edit, name='pemilik_edit'),
    path('pemilik/<int:id>/hapus/', views.pemilik_hapus, name='pemilik_hapus'),

    # ==========================================
    # LAPORAN TRANSAKSI
    # ==========================================
    path('laporan/', views.laporan_view, name='laporan'),
    path('laporan/tambah/', views.laporan_tambah, name='laporan_tambah'),
    path('laporan/<int:id>/', views.laporan_detail, name='laporan_detail'),
    path('laporan/<int:id>/edit/', views.laporan_edit, name='laporan_edit'),
    path('laporan/<int:id>/hapus/', views.laporan_hapus, name='laporan_hapus'),
    path(
    "ambil-total/<int:id>/",
    views.ambil_total_pendapatan,
    name="ambil_total",
),

]