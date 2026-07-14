from django.db import models

# Create your models here.

class Users(models.Model):
    # id_user otomatis jadi id (PK)
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=255)
    nama_lengkap = models.CharField(max_length=100)
    email = models.EmailField(max_length=100, unique=True)
    no_hp = models.CharField(max_length=20)
    role = models.CharField(max_length=50) # 'calon', 'panitia', 'admin'
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nama_lengkap


class CalonMahasiswa(models.Model):
    id_user = models.ForeignKey(Users, on_delete=models.CASCADE)
    nik = models.CharField(max_length=20)
    tempat_lahir = models.CharField(max_length=100)
    tanggal_lahir = models.DateField()
    jenis_kelamin = models.CharField(max_length=1) # 'L' / 'P'
    alamat = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Calon: {self.id_user.nama_lengkap}"


class Pendaftaran(models.Model):
    id_calon = models.ForeignKey(CalonMahasiswa, on_delete=models.CASCADE)
    tanggal_daftar = models.DateTimeField()
    jalur_pendaftaran = models.CharField(max_length=50)
    prodi_pilihan = models.CharField(max_length=100)
    status = models.CharField(max_length=50) # 'draft', 'submit', 'verifikasi', etc.
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pendaftaran - {self.id_calon.id_user.nama_lengkap}"


class FormulirPendaftaran(models.Model):
    id_pendaftaran = models.ForeignKey(Pendaftaran, on_delete=models.CASCADE)
    nama_ayah = models.CharField(max_length=100)
    nama_ibu = models.CharField(max_length=100)
    alamat_asal = models.TextField()
    sekolah_asal = models.CharField(max_length=100)
    tahun_lulus = models.IntegerField()
    no_ijazah = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Formulir {self.id_pendaftaran.id_calon.id_user.nama_lengkap}"


class DokumenPersyaratan(models.Model):
    id_pendaftaran = models.ForeignKey(Pendaftaran, on_delete=models.CASCADE)
    jenis_dokumen = models.CharField(max_length=100)
    file_path = models.CharField(max_length=255)
    keterangan = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.jenis_dokumen} - {self.id_pendaftaran.id_calon.id_user.nama_lengkap}"


class Panitia(models.Model):
    id_user = models.ForeignKey(Users, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Panitia: {self.id_user.nama_lengkap}"


class VerifikasiBerkas(models.Model):
    id_dokumen = models.ForeignKey(DokumenPersyaratan, on_delete=models.CASCADE)
    id_panitia = models.ForeignKey(Panitia, on_delete=models.CASCADE)
    status = models.CharField(max_length=50) # 'valid', 'tidak_valid'
    catatan = models.TextField()
    tanggal_verifikasi = models.DateTimeField()

    def __str__(self):
        return f"Verifikasi Dokumen {self.id_dokumen.id}"


class Seleksi(models.Model):
    id_pendaftaran = models.ForeignKey(Pendaftaran, on_delete=models.CASCADE)
    tahap = models.CharField(max_length=100)
    nilai = models.DecimalField(max_digits=5, decimal_places=2)
    hasil = models.CharField(max_length=50) # 'lulus', 'tidak_lulus'
    tanggal_seleksi = models.DateTimeField()
    catatan = models.TextField()

    def __str__(self):
        return f"Seleksi {self.id_pendaftaran.id_calon.id_user.nama_lengkap} - {self.hasil}"


class Pengumuman(models.Model):
    id_seleksi = models.ForeignKey(Seleksi, on_delete=models.CASCADE)
    judul = models.CharField(max_length=150)
    isi = models.TextField()
    tanggal_publish = models.DateTimeField()

    def __str__(self):
        return self.judul


class StatusPendaftaran(models.Model):
    id_pendaftaran = models.ForeignKey(Pendaftaran, on_delete=models.CASCADE)
    status = models.CharField(max_length=50) # 'draft', 'submit', etc.
    keterangan = models.TextField()
    tanggal_status = models.DateTimeField()

    def __str__(self):
        return f"Status: {self.status}"


class Notifikasi(models.Model):
    id_pendaftaran = models.ForeignKey(Pendaftaran, on_delete=models.CASCADE)
    judul = models.CharField(max_length=150)
    pesan = models.TextField()
    tanggal_kirim = models.DateTimeField()
    status_baca = models.CharField(max_length=50) # 'belum', 'sudah'

    def __str__(self):
        return self.judul


class Admin(models.Model):
    id_user = models.ForeignKey(Users, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Admin: {self.id_user.nama_lengkap}"


class Laporan(models.Model):
    id_admin = models.ForeignKey(Admin, on_delete=models.CASCADE)
    jenis_laporan = models.CharField(max_length=100) # 'jumlah_pendaftar', 'mahasiswa_diterima'
    periode_mulai = models.DateField()
    periode_selesai = models.DateField()
    file_laporan = models.CharField(max_length=255)
    tanggal_generate = models.DateTimeField()

    def __str__(self):
        return f"Laporan {self.jenis_laporan}"