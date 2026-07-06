from django.db import models
class Pelanggan(models.Model):
    # id_pelanggan otomatis dibuat oleh Django sebagai primary key
    nama = models.CharField(max_length=255)
    no_hp = models.CharField(max_length=20)

    def __str__(self):
        return self.nama


class Lapangan(models.Model):
    nama_lapangan = models.CharField(max_length=255)
    harga_sewa = models.IntegerField()

    def __str__(self):
        return self.nama_lapangan


class Admin(models.Model):
    nama = models.CharField(max_length=255)
    peran = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.nama} ({self.peran})"


class Pemilik_Lapangan(models.Model):
    nama = models.CharField(max_length=255)
    no_hp = models.CharField(max_length=20)

    def __str__(self):
        return self.nama


class Booking(models.Model):
    id_pelanggan = models.ForeignKey(Pelanggan, on_delete=models.CASCADE)
    id_lapangan = models.ForeignKey(Lapangan, on_delete=models.CASCADE)
    tanggal_main = models.DateTimeField()
    slot_waktu = models.CharField(max_length=100)
    status_booking = models.CharField(max_length=50)

    def __str__(self):
        return f"Booking #{self.id} - {self.id_pelanggan.nama}"


class Pembayaran(models.Model):
    id_booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    id_admin = models.ForeignKey(Admin, on_delete=models.CASCADE)
    tanggal_bayar = models.DateTimeField()
    total_bayar = models.IntegerField()
    status_pembayaran = models.CharField(max_length=50)

    def __str__(self):
        return f"Bayar #{self.id} - Booking #{self.id_booking.id}"


class Laporan_Transaksi(models.Model):
    id_pemilik = models.ForeignKey(Pemilik_Lapangan, on_delete=models.CASCADE)
    id_pembayaran = models.ForeignKey(Pembayaran, on_delete=models.CASCADE)
    tanggal_laporan = models.DateTimeField()
    total_pendapatan = models.IntegerField()

    def __str__(self):
        return f"Laporan #{self.id} - {self.id_pemilik.nama}"