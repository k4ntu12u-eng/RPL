from django import forms
import re
from .models import (
    Pelanggan,
    Lapangan,
    Booking,
    Admin,
    Pembayaran,
    PemilikLapangan,
    LaporanTransaksi,
)

class PelangganForm(forms.ModelForm):

    class Meta:
        model = Pelanggan
        fields = "__all__"

    def clean_nama(self):
        nama = self.cleaned_data.get("nama")

        if not re.match(r'^[A-Za-z\s]+$', nama):
            raise forms.ValidationError(
                "Nama hanya boleh menggunakan huruf."
            )

        return nama

    def clean_no_hp(self):
        no_hp = self.cleaned_data.get("no_hp")

        if not no_hp.isdigit():
            raise forms.ValidationError(
                "Nomor HP hanya boleh berisi angka."
            )

        if len(no_hp) != 12:
            raise forms.ValidationError(
                "Nomor HP harus terdiri dari tepat 12 angka."
            )

        return no_hp

class LapanganForm(forms.ModelForm):

    class Meta:
        model = Lapangan
        fields = "__all__"

    def clean_nama_lapangan(self):
        nama_lapangan = self.cleaned_data.get("nama_lapangan")

        if not re.match(r'^[A-Za-z\s]+$', nama_lapangan):
            raise forms.ValidationError(
                "Nama lapangan hanya boleh menggunakan huruf."
            )

        return nama_lapangan


    def clean_harga_sewa(self):
        harga_sewa = self.cleaned_data.get("harga_sewa")

        if harga_sewa is None:
            raise forms.ValidationError(
                "Harga sewa wajib diisi."
            )

        if harga_sewa < 0:
            raise forms.ValidationError(
                "Harga sewa tidak boleh kurang dari 0."
            )

        return harga_sewa

class BookingForm(forms.ModelForm):

    SLOT_WAKTU = [
        ("08:00 - 09:00", "08:00 - 09:00"),
        ("09:00 - 10:00", "09:00 - 10:00"),
        ("10:00 - 11:00", "10:00 - 11:00"),
        ("11:00 - 12:00", "11:00 - 12:00"),
        ("12:00 - 13:00", "12:00 - 13:00"),
        ("13:00 - 14:00", "13:00 - 14:00"),
        ("14:00 - 15:00", "14:00 - 15:00"),
        ("15:00 - 16:00", "15:00 - 16:00"),
        ("16:00 - 17:00", "16:00 - 17:00"),
        ("17:00 - 18:00", "17:00 - 18:00"),
        ("18:00 - 19:00", "18:00 - 19:00"),
        ("19:00 - 20:00", "19:00 - 20:00"),
        ("20:00 - 21:00", "20:00 - 21:00"),
        ("21:00 - 22:00", "21:00 - 22:00"),
    ]

    class Meta:
        model = Booking
        fields = "__all__"

        widgets = {
            "tanggal_main": forms.DateTimeInput(
                attrs={
                    "type": "datetime-local"
                },
                format="%Y-%m-%dT%H:%M"
            ),
           "slot_waktu": forms.Select(
    choices=[
        ("08:00 - 09:00", "08:00 - 09:00"),
        ("09:00 - 10:00", "09:00 - 10:00"),
        ("10:00 - 11:00", "10:00 - 11:00"),
        ("11:00 - 12:00", "11:00 - 12:00"),
        ("12:00 - 13:00", "12:00 - 13:00"),
        ("13:00 - 14:00", "13:00 - 14:00"),
        ("14:00 - 15:00", "14:00 - 15:00"),
        ("15:00 - 16:00", "15:00 - 16:00"),
        ("16:00 - 17:00", "16:00 - 17:00"),
        ("17:00 - 18:00", "17:00 - 18:00"),
        ("18:00 - 19:00", "18:00 - 19:00"),
        ("19:00 - 20:00", "19:00 - 20:00"),
        ("20:00 - 21:00", "20:00 - 21:00"),
        ("21:00 - 22:00", "21:00 - 22:00"),
    ]
),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["tanggal_main"].input_formats = [
            "%Y-%m-%dT%H:%M"
        ]

import re

class AdminForm(forms.ModelForm):

    class Meta:
        model = Admin
        fields = "__all__"

        widgets = {
            "peran": forms.Select(
                choices=[
                    ("Pengelola Admin", "Pengelola Admin"),
                    ("Pengelola Pelanggan", "Pengelola Pelanggan"),
                    ("Pengelola Booking", "Pengelola Booking"),
                    ("Pengelola Pembayaran", "Pengelola Pembayaran"),
                    ("Pengelola Laporan", "Pengelola Laporan"),
                ]
            ),
        }

    def clean_nama(self):
        nama = self.cleaned_data.get("nama")

        if not re.match(r'^[A-Za-z\s]+$', nama):
            raise forms.ValidationError(
                "Nama hanya boleh menggunakan huruf."
            )

        return nama

class PembayaranForm(forms.ModelForm):

    class Meta:
        model = Pembayaran
        fields = "__all__"

        widgets = {
            "tanggal_bayar": forms.DateTimeInput(
                attrs={
                    "type": "datetime-local",
                    "class": "form-control"
                },
                format="%Y-%m-%dT%H:%M"
            ),

            "total_bayar": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "readonly": True
                }
            ),
        }


    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.fields["tanggal_bayar"].input_formats = [
            "%Y-%m-%dT%H:%M"
        ]


        # Saat edit pembayaran
        if self.instance.pk:

            self.initial["total_bayar"] = (
                self.instance.booking.lapangan.harga_sewa
            )


        # Saat tambah pembayaran dan booking dipilih
        if "booking" in self.data:

            try:

                booking_id = self.data.get("booking")

                booking = Booking.objects.get(
                    id=booking_id
                )

                self.initial["total_bayar"] = (
                    booking.lapangan.harga_sewa
                )

            except:
                pass



    def clean(self):

        cleaned_data = super().clean()

        booking = cleaned_data.get("booking")

        if booking:

            harga = booking.lapangan.harga_sewa

            cleaned_data["total_bayar"] = harga

            self.instance.total_bayar = harga


        return cleaned_data

class PemilikLapanganForm(forms.ModelForm):

    class Meta:
        model = PemilikLapangan
        fields = "__all__"

    def clean_nama(self):
        nama = self.cleaned_data.get("nama")

        if not re.match(r'^[A-Za-z\s]+$', nama):
            raise forms.ValidationError(
                "Nama hanya boleh menggunakan huruf."
            )

        return nama

    def clean_no_hp(self):
        no_hp = self.cleaned_data.get("no_hp")

        # Hanya boleh angka
        if not no_hp.isdigit():
            raise forms.ValidationError(
                "Nomor HP hanya boleh berisi angka."
            )

        # Harus tepat 12 digit
        if len(no_hp) != 12:
            raise forms.ValidationError(
                "Nomor HP harus terdiri dari tepat 12 angka."
            )

        return no_hp

class LaporanTransaksiForm(forms.ModelForm):

    class Meta:
        model = LaporanTransaksi
        fields = "__all__"

        widgets = {
            "tanggal_laporan": forms.DateTimeInput(
                attrs={
                    "type": "datetime-local",
                    "class": "form-control"
                },
                format="%Y-%m-%dT%H:%M"
            ),

            "total_pendapatan": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "readonly": True
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["tanggal_laporan"].input_formats = [
            "%Y-%m-%dT%H:%M"
        ]

        # Saat edit
        if self.instance.pk:
            self.initial["total_pendapatan"] = (
                self.instance.pembayaran.total_bayar
            )

        # Saat tambah
        if "pembayaran" in self.data:
            try:
                pembayaran = Pembayaran.objects.get(
                    id=self.data.get("pembayaran")
                )

                self.initial["total_pendapatan"] = (
                    pembayaran.total_bayar
                )
            except Pembayaran.DoesNotExist:
                pass

    def clean(self):

        cleaned_data = super().clean()

        pembayaran = cleaned_data.get("pembayaran")

        if pembayaran:

            total = pembayaran.total_bayar

            cleaned_data["total_pendapatan"] = total

            self.instance.total_pendapatan = total

        return cleaned_data