from django.http import HttpResponse
from django.shortcuts import render

# ======================
# PELANGGAN
# ======================
def pelanggan_list(request):    
    return render(request, 'nama_template.html')

def pelanggan_create(request):
    return HttpResponse("Tambah pelanggan")

def pelanggan_detail(request, id):
    return HttpResponse(f"Detail pelanggan {id}")

def pelanggan_edit(request, id):
    return HttpResponse(f"Edit pelanggan {id}")

def pelanggan_delete(request, id):
    return HttpResponse(f"Hapus pelanggan {id}")


# ======================
# LAPANGAN
# ======================
def lapangan_list(request):
    return HttpResponse("List lapangan")

def lapangan_create(request):
    return HttpResponse("Tambah lapangan")

def lapangan_detail(request, id):
    return HttpResponse(f"Detail lapangan {id}")

def lapangan_edit(request, id):
    return HttpResponse(f"Edit lapangan {id}")

def lapangan_delete(request, id):
    return HttpResponse(f"Hapus lapangan {id}")


# ======================
# BOOKING
# ======================
def booking_list(request):
    return HttpResponse("List booking")

def booking_create(request):
    return HttpResponse("Tambah booking")

def booking_detail(request, id):
    return HttpResponse(f"Detail booking {id}")

def booking_edit(request, id):
    return HttpResponse(f"Edit booking {id}")

def booking_delete(request, id):
    return HttpResponse(f"Hapus booking {id}")


# ======================
# PEMBAYARAN
# ======================
def pembayaran_list(request):
    return HttpResponse("List pembayaran")

def pembayaran_create(request):
    return HttpResponse("Tambah pembayaran")

def pembayaran_detail(request, id):
    return HttpResponse(f"Detail pembayaran {id}")

def pembayaran_edit(request, id):
    return HttpResponse(f"Edit pembayaran {id}")

def pembayaran_delete(request, id):
    return HttpResponse(f"Hapus pembayaran {id}")


# ======================
# ADMIN
# ======================
def admin_list(request):
    return HttpResponse("List admin")

def admin_detail(request, id):
    return HttpResponse(f"Detail admin {id}")


# ======================
# PEMILIK
# ======================
def pemilik_list(request):
    return HttpResponse("List pemilik")

def pemilik_detail(request, id):
    return HttpResponse(f"Detail pemilik {id}")


# ======================
# LAPORAN
# ======================
def laporan_list(request):
    return HttpResponse("List laporan transaksi")

def laporan_detail(request, id):
    return HttpResponse(f"Detail laporan {id}")