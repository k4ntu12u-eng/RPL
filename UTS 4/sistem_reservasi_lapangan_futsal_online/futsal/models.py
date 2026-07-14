from django.db import models


# =====================================
# PELANGGAN
# =====================================
class Pelanggan(models.Model):
    nama = models.CharField(max_length=100)
    no_hp = models.CharField(max_length=20)

    def __str__(self):
        return self.nama


# =====================================
# LAPANGAN
# =====================================
class Lapangan(models.Model):
    nama_lapangan = models.CharField(max_length=100)
    harga_sewa = models.IntegerField()

    def __str__(self):
        return self.nama_lapangan

# =====================================
# ADMIN
# =====================================
class Admin(models.Model):
    nama = models.CharField(max_length=100)
    peran = models.CharField(max_length=50)

    def __str__(self):
        return self.nama


# =====================================
# BOOKING
# =====================================
class Booking(models.Model):

    STATUS = [
        ("Pending", "Pending"),
        ("Disetujui", "Disetujui"),
        ("Selesai", "Selesai"),
        ("Batal", "Batal"),
    ]

    pelanggan = models.ForeignKey(Pelanggan, on_delete=models.CASCADE)
    lapangan = models.ForeignKey(Lapangan, on_delete=models.CASCADE)
    tanggal_main = models.DateTimeField()
    slot_waktu = models.CharField(max_length=50)
    status_booking = models.CharField(
        max_length=20,
        choices=STATUS
    )

    def __str__(self):
        return f"Booking {self.pelanggan.nama}"


# =====================================
# PEMBAYARAN
# =====================================
class Pembayaran(models.Model):

    STATUS = [
        ("Belum Lunas", "Belum Lunas"),
        ("Lunas", "Lunas"),
    ]

    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    admin = models.ForeignKey(Admin, on_delete=models.CASCADE)
    tanggal_bayar = models.DateTimeField()
    total_bayar = models.IntegerField()
    status_pembayaran = models.CharField(
        max_length=20,
        choices=STATUS
    )

    def __str__(self):
        return f"Pembayaran {self.booking.id}"

# =====================================
# PEMILIK LAPANGAN
# =====================================
class PemilikLapangan(models.Model):
    nama = models.CharField(max_length=100)
    no_hp = models.CharField(max_length=20)

    def __str__(self):
        return self.nama


# =====================================
# LAPORAN TRANSAKSI
# =====================================
class LaporanTransaksi(models.Model):
    pemilik = models.ForeignKey(PemilikLapangan, on_delete=models.CASCADE)
    pembayaran = models.ForeignKey(Pembayaran, on_delete=models.CASCADE)
    tanggal_laporan = models.DateTimeField()
    total_pendapatan = models.CharField(max_length=20)

    def __str__(self):
        return f"Laporan {self.id}"