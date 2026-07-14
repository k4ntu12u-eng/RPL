from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse

from .models import (
    Pelanggan,
    Lapangan,
    Booking,
    Admin,
    Pembayaran,
    PemilikLapangan,
    LaporanTransaksi,
)

from .forms import (
    PelangganForm,
    LapanganForm,
    BookingForm,
    AdminForm,
    PembayaranForm,
    PemilikLapanganForm,
    LaporanTransaksiForm,
)

from .services import (
    PelangganService,
    LapanganService,
    BookingService,
    AdminService,
    PembayaranService,
    PemilikLapanganService,
    LaporanTransaksiService,
)


# ==========================================
# HOME
# ==========================================
def index(request):
    return render(request, "index.html")


# ==========================================
# PELANGGAN
# ==========================================
def pelanggan_view(request):
    data = Pelanggan.objects.all()

    return render(request, "pelanggan.html", {
        "title": "Data Pelanggan",
        "data": data,
    })


def pelanggan_tambah(request):

    if request.method == "POST":
        form = PelangganForm(request.POST)

        if form.is_valid():
            PelangganService.tambah(form.cleaned_data)
            return redirect("pelanggan")

    else:
        form = PelangganForm()

    return render(request, "tambah_pelanggan.html", {
        "title": "Tambah Pelanggan",
        "form": form,
    })


def pelanggan_detail(request, id):

    pelanggan = get_object_or_404(Pelanggan, id=id)

    return render(request, "detail_pelanggan.html", {
        "title": "Detail Pelanggan",
        "pelanggan": pelanggan,
    })


def pelanggan_edit(request, id):

    pelanggan = get_object_or_404(Pelanggan, id=id)

    if request.method == "POST":
        form = PelangganForm(request.POST, instance=pelanggan)

        if form.is_valid():
            form.save()
            return redirect("pelanggan")

    else:
        form = PelangganForm(instance=pelanggan)

    return render(request, "edit_pelanggan.html", {
        "title": "Edit Pelanggan",
        "form": form,
        "pelanggan": pelanggan,
    })


def pelanggan_hapus(request, id):

    pelanggan = get_object_or_404(Pelanggan, id=id)

    if request.method == "POST":
        pelanggan.delete()
        return redirect("pelanggan")

    return render(request, "hapus_pelanggan.html", {
        "title": "Hapus Pelanggan",
        "pelanggan": pelanggan,
    })


# ==========================================
# LAPANGAN
# ==========================================
def lapangan_view(request):
    data = Lapangan.objects.all()

    return render(request, "lapangan.html", {
        "title": "Data Lapangan",
        "data": data,
    })


def lapangan_tambah(request):

    if request.method == "POST":
        form = LapanganForm(request.POST)

        if form.is_valid():
            LapanganService.tambah(form.cleaned_data)
            return redirect("lapangan")

    else:
        form = LapanganForm()

    return render(request, "tambah_lapangan.html", {
        "title": "Tambah Lapangan",
        "form": form,
    })


def lapangan_detail(request, id):

    lapangan = get_object_or_404(Lapangan, id=id)

    return render(request, "detail_lapangan.html", {
        "title": "Detail Lapangan",
        "lapangan": lapangan,
    })


def lapangan_edit(request, id):

    lapangan = get_object_or_404(Lapangan, id=id)

    if request.method == "POST":
        form = LapanganForm(request.POST, instance=lapangan)

        if form.is_valid():
            form.save()
            return redirect("lapangan")

    else:
        form = LapanganForm(instance=lapangan)

    return render(request, "edit_lapangan.html", {
        "title": "Edit Lapangan",
        "form": form,
        "lapangan": lapangan,
    })


def lapangan_hapus(request, id):

    lapangan = get_object_or_404(Lapangan, id=id)

    if request.method == "POST":
        lapangan.delete()
        return redirect("lapangan")

    return render(request, "hapus_lapangan.html", {
        "title": "Hapus Lapangan",
        "lapangan": lapangan,
    })

# ==========================================
# BOOKING
# ==========================================
def booking_view(request):
    data = Booking.objects.all()

    return render(request, "booking.html", {
        "title": "Data Booking",
        "data": data,
    })


def booking_tambah(request):

    if request.method == "POST":
        form = BookingForm(request.POST)

        if form.is_valid():
            BookingService.tambah(form.cleaned_data)
            return redirect("booking")

    else:
        form = BookingForm()

    return render(request, "tambah_booking.html", {
        "title": "Tambah Booking",
        "form": form,
    })


def booking_detail(request, id):

    booking = get_object_or_404(Booking, id=id)

    return render(request, "detail_booking.html", {
        "title": "Detail Booking",
        "booking": booking,
    })


def booking_edit(request, id):

    booking = get_object_or_404(Booking, id=id)

    if request.method == "POST":
        form = BookingForm(request.POST, instance=booking)

        if form.is_valid():
            form.save()
            return redirect("booking")

    else:
        form = BookingForm(instance=booking)

    return render(request, "edit_booking.html", {
        "title": "Edit Booking",
        "form": form,
        "booking": booking,
    })


def booking_hapus(request, id):

    booking = get_object_or_404(Booking, id=id)

    if request.method == "POST":
        booking.delete()
        return redirect("booking")

    return render(request, "hapus_booking.html", {
        "title": "Hapus Booking",
        "booking": booking,
    })


# ==========================================
# ADMIN
# ==========================================
def admin_view(request):
    data = Admin.objects.all()

    return render(request, "admin_panel.html", {
        "title": "Data Admin",
        "data": data,
    })


def admin_tambah(request):

    if request.method == "POST":
        form = AdminForm(request.POST)

        if form.is_valid():
            AdminService.tambah(form.cleaned_data)
            return redirect("admin")

    else:
        form = AdminForm()

    return render(request, "tambah_admin.html", {
        "title": "Tambah Admin",
        "form": form,
    })


def admin_detail(request, id):

    admin = get_object_or_404(Admin, id=id)

    return render(request, "detail_admin.html", {
        "title": "Detail Admin",
        "admin": admin,
    })


def admin_edit(request, id):

    admin = get_object_or_404(Admin, id=id)

    if request.method == "POST":
        form = AdminForm(request.POST, instance=admin)

        if form.is_valid():
            form.save()
            return redirect("admin")

    else:
        form = AdminForm(instance=admin)

    return render(request, "edit_admin.html", {
        "title": "Edit Admin",
        "form": form,
        "admin": admin,
    })


def admin_hapus(request, id):

    admin = get_object_or_404(Admin, id=id)

    if request.method == "POST":
        admin.delete()
        return redirect("admin")

    return render(request, "hapus_admin.html", {
        "title": "Hapus Admin",
        "admin": admin,
    })

# ==========================================
# PEMBAYARAN
# ==========================================

def pembayaran_view(request):

    data = Pembayaran.objects.all()

    return render(request, "pembayaran.html", {
        "title": "Data Pembayaran",
        "data": data,
    })


def pembayaran_tambah(request):

    if request.method == "POST":

        form = PembayaranForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("pembayaran")

    else:

        form = PembayaranForm()


    return render(request, "tambah_pembayaran.html", {
        "title": "Tambah Pembayaran",
        "form": form,
    })



def ambil_harga(request, id):

    booking = get_object_or_404(
        Booking,
        id=id
    )

    harga = booking.lapangan.harga_sewa


    return JsonResponse({
        "harga": harga
    })



def pembayaran_detail(request, id):

    pembayaran = get_object_or_404(
        Pembayaran,
        id=id
    )


    return render(request, "detail_pembayaran.html", {
        "title": "Detail Pembayaran",
        "pembayaran": pembayaran,
    })



def pembayaran_edit(request, id):

    pembayaran = get_object_or_404(
        Pembayaran,
        id=id
    )


    if request.method == "POST":

        form = PembayaranForm(
            request.POST,
            instance=pembayaran
        )


        if form.is_valid():

            form.save()

            return redirect("pembayaran")


    else:

        form = PembayaranForm(
            instance=pembayaran
        )


    return render(request, "edit_pembayaran.html", {

        "title": "Edit Pembayaran",

        "form": form,

        "pembayaran": pembayaran,

    })



def pembayaran_hapus(request, id):

    pembayaran = get_object_or_404(
        Pembayaran,
        id=id
    )


    if request.method == "POST":

        pembayaran.delete()

        return redirect("pembayaran")


    return render(request, "hapus_pembayaran.html", {

        "title": "Hapus Pembayaran",

        "pembayaran": pembayaran,

    })



# ==========================================
# PEMILIK LAPANGAN
# ==========================================
def pemilik_view(request):
    data = PemilikLapangan.objects.all()

    return render(request, "pemilik.html", {
        "title": "Data Pemilik Lapangan",
        "data": data,
    })


def pemilik_tambah(request):

    if request.method == "POST":
        form = PemilikLapanganForm(request.POST)

        if form.is_valid():
            PemilikLapanganService.tambah(form.cleaned_data)
            return redirect("pemilik")

    else:
        form = PemilikLapanganForm()

    return render(request, "tambah_pemilik.html", {
        "title": "Tambah Pemilik Lapangan",
        "form": form,
    })


def pemilik_detail(request, id):

    pemilik = get_object_or_404(PemilikLapangan, id=id)

    return render(request, "detail_pemilik.html", {
        "title": "Detail Pemilik Lapangan",
        "pemilik": pemilik,
    })


def pemilik_edit(request, id):

    pemilik = get_object_or_404(PemilikLapangan, id=id)

    if request.method == "POST":
        form = PemilikLapanganForm(request.POST, instance=pemilik)

        if form.is_valid():
            form.save()
            return redirect("pemilik")

    else:
        form = PemilikLapanganForm(instance=pemilik)

    return render(request, "edit_pemilik.html", {
        "title": "Edit Pemilik Lapangan",
        "form": form,
        "pemilik": pemilik,
    })


def pemilik_hapus(request, id):

    pemilik = get_object_or_404(PemilikLapangan, id=id)

    if request.method == "POST":
        pemilik.delete()
        return redirect("pemilik")

    return render(request, "hapus_pemilik.html", {
        "title": "Hapus Pemilik Lapangan",
        "pemilik": pemilik,
    })


# ==========================================
# LAPORAN TRANSAKSI
# ==========================================
def laporan_view(request):
    data = LaporanTransaksi.objects.all()

    return render(request, "laporan.html", {
        "title": "Laporan Transaksi",
        "data": data,
    })


def laporan_tambah(request):

    if request.method == "POST":
        form = LaporanTransaksiForm(request.POST)

        if form.is_valid():
            LaporanTransaksiService.tambah(form.cleaned_data)
            return redirect("laporan")

    else:
        form = LaporanTransaksiForm()

    return render(request, "tambah_laporan.html", {
        "title": "Tambah Laporan Transaksi",
        "form": form,
    })


def laporan_detail(request, id):

    laporan = get_object_or_404(LaporanTransaksi, id=id)

    return render(request, "detail_laporan.html", {
        "title": "Detail Laporan Transaksi",
        "laporan": laporan,
    })


def laporan_edit(request, id):

    laporan = get_object_or_404(LaporanTransaksi, id=id)

    if request.method == "POST":
        form = LaporanTransaksiForm(request.POST, instance=laporan)

        if form.is_valid():
            form.save()
            return redirect("laporan")

    else:
        form = LaporanTransaksiForm(instance=laporan)

    return render(request, "edit_laporan.html", {
        "title": "Edit Laporan Transaksi",
        "form": form,
        "laporan": laporan,
    })


def laporan_hapus(request, id):

    laporan = get_object_or_404(LaporanTransaksi, id=id)

    if request.method == "POST":
        laporan.delete()
        return redirect("laporan")

    return render(request, "hapus_laporan.html", {
        "title": "Hapus Laporan Transaksi",
        "laporan": laporan,
    })

def ambil_total_pendapatan(request, id):

    pembayaran = get_object_or_404(
        Pembayaran,
        id=id
    )

    return JsonResponse({
        "total": pembayaran.total_bayar
    })