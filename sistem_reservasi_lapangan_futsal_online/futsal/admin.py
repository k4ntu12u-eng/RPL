from django.contrib import admin
from .models import (
    Pelanggan, Lapangan, Admin as AppAdmin, 
    Pemilik_Lapangan, Booking, Pembayaran, Laporan_Transaksi
)

admin.site.register(Pelanggan)
admin.site.register(Lapangan)
admin.site.register(AppAdmin) # Menggunakan alias AppAdmin agar tidak bentrok dengan modul admin bawaan
admin.site.register(Pemilik_Lapangan)
admin.site.register(Booking)
admin.site.register(Pembayaran)
admin.site.register(Laporan_Transaksi)