from django.contrib import admin

# Register your models here.

from .models import (
    Users, CalonMahasiswa, Pendaftaran, FormulirPendaftaran,
    DokumenPersyaratan, Panitia, VerifikasiBerkas, Seleksi,
    Pengumuman, StatusPendaftaran, Notifikasi, Admin as AppAdmin, Laporan
)

admin.site.register(Users)
admin.site.register(CalonMahasiswa)
admin.site.register(Pendaftaran)
admin.site.register(FormulirPendaftaran)
admin.site.register(DokumenPersyaratan)
admin.site.register(Panitia)
admin.site.register(VerifikasiBerkas)
admin.site.register(Seleksi)
admin.site.register(Pengumuman)
admin.site.register(StatusPendaftaran)
admin.site.register(Notifikasi)
admin.site.register(AppAdmin)
admin.site.register(Laporan)