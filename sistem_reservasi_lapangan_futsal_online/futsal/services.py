from .models import (
    Pelanggan,
    Lapangan,
    Booking,
    Admin,
    Pembayaran,
    PemilikLapangan,
    LaporanTransaksi,
)


# ==========================
# PELANGGAN
# ==========================
class PelangganService:

    @staticmethod
    def tambah(data):
        return Pelanggan.objects.create(**data)


# ==========================
# LAPANGAN
# ==========================
class LapanganService:

    @staticmethod
    def tambah(data):
        return Lapangan.objects.create(**data)


# ==========================
# BOOKING
# ==========================
class BookingService:

    @staticmethod
    def tambah(data):
        return Booking.objects.create(**data)


# ==========================
# ADMIN
# ==========================
class AdminService:

    @staticmethod
    def tambah(data):
        return Admin.objects.create(**data)


# ==========================
# PEMBAYARAN
# ==========================
class PembayaranService:

    @staticmethod
    def tambah(data):
        return Pembayaran.objects.create(**data)


# ==========================
# PEMILIK LAPANGAN
# ==========================
class PemilikLapanganService:

    @staticmethod
    def tambah(data):
        return PemilikLapangan.objects.create(**data)


# ==========================
# LAPORAN TRANSAKSI
# ==========================
class LaporanTransaksiService:

    @staticmethod
    def tambah(data):
        return LaporanTransaksi.objects.create(**data)