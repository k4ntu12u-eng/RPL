from django.shortcuts import render

# ======================
# PELANGGAN
# ======================
def pelanggan_list(request):
    return render(request, 'pelanggan/list.html')

def pelanggan_create(request):
    return render(request, 'pelanggan/create.html')

def pelanggan_detail(request, id):
    return render(request, 'pelanggan/detail.html')

def pelanggan_edit(request, id):
    return render(request, 'pelanggan/edit.html')

def pelanggan_delete(request, id):
    return render(request, 'pelanggan/delete.html')


# ======================
# LAPANGAN
# ======================
def lapangan_list(request):
    return render(request, 'lapangan/list.html')

def lapangan_create(request):
    return render(request, 'lapangan/create.html')

def lapangan_detail(request, id):
    return render(request, 'lapangan/detail.html')

def lapangan_edit(request, id):
    return render(request, 'lapangan/edit.html')

def lapangan_delete(request, id):
    return render(request, 'lapangan/delete.html')


# ======================
# BOOKING
# ======================
def booking_list(request):
    return render(request, 'booking/list.html')

def booking_create(request):
    return render(request, 'booking/create.html')

def booking_detail(request, id):
    return render(request, 'booking/detail.html')

def booking_edit(request, id):
    return render(request, 'booking/edit.html')

def booking_delete(request, id):
    return render(request, 'booking/delete.html')


# ======================
# PEMBAYARAN
# ======================
def pembayaran_list(request):
    return render(request, 'pembayaran/list.html')

def pembayaran_create(request):
    return render(request, 'pembayaran/create.html')

def pembayaran_detail(request, id):
    return render(request, 'pembayaran/detail.html')

def pembayaran_edit(request, id):
    return render(request, 'pembayaran/edit.html')

def pembayaran_delete(request, id):
    return render(request, 'pembayaran/delete.html')


# ======================
# ADMIN
# ======================
def admin_list(request):
    return render(request, 'admin_app/list.html')

def admin_detail(request, id):
    return render(request, 'admin_app/detail.html')


# ======================
# PEMILIK
# ======================
def pemilik_list(request):
    return render(request, 'pemilik/list.html')

def pemilik_detail(request, id):
    return render(request, 'pemilik/detail.html')


# ======================
# LAPORAN
# ======================
def laporan_list(request):
    return render(request, 'laporan/list.html')

def laporan_detail(request, id):
    return render(request, 'laporan/detail.html')