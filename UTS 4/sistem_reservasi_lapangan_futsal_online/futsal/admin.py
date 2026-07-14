from django.contrib import admin
from .models import Pelanggan, Lapangan, Booking, Admin, Pembayaran, PemilikLapangan, LaporanTransaksi

admin.site.register(Pelanggan)
admin.site.register(Lapangan)
admin.site.register(Booking)
admin.site.register(Admin)
admin.site.register(Pembayaran)
admin.site.register(PemilikLapangan)
admin.site.register(LaporanTransaksi)