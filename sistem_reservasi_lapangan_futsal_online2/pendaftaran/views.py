from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Users
from .froms import UsersForm  # Mengimpor form dari file froms.py (typo dari forms)

# ==========================================
# 0. AUTENTIKASI (LOGIN, REGISTER, LOGOUT)
# ==========================================

def login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        try:
            # Menggunakan field 'pasword' sesuai database/model Anda
            akun = Users.objects.get(
                username=username,
                pasword=password
            )

            request.session["id_user"] = akun.id_user
            request.session["username"] = akun.username
            request.session["role"] = akun.role

            if akun.role == "admin":
                return redirect("admin_view")  # Masuk ke dashboard admin panel
            elif akun.role == "penjual":
                return redirect("home_penjual")
            else:
                return redirect("homePembeli")

        except Users.DoesNotExist:
            return render(request, "login.html", {
                "error": "Username atau Password salah"
            })

    return render(request, "login.html")


def register(request):
    if request.method == "POST":
        username = request.POST.get("username")

        if Users.objects.filter(username=username).exists():
            return render(request, "regis.html", {
                "error": "Username sudah digunakan"
            })

        Users.objects.create(
            username=username,
            pasword=request.POST.get("password"),
            nama=request.POST.get("nama"),
            no_telepon=request.POST.get("telepon"),
            alamat=request.POST.get("alamat"),
            role="pembeli"
        )
        return redirect("login")

    return render(request, "regis.html")


def logout(request):
    request.session.flush()
    return redirect("login")


# --- BERANDA UTAMA ---
def home_view(request):
    return render(request, 'home.html')


# ================= 1. VIEWS PELANGGAN (PROTECTED) =================
def pelanggan_view(request): 
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'pelanggan/index.html')

def tambah_pelanggan_view(request):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'pelanggan/tambah.html')

def detail_pelanggan_view(request, id):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'pelanggan/detail.html')

def edit_pelanggan_view(request, id):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'pelanggan/edit.html')

def hapus_pelanggan_view(request, id):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'pelanggan/hapus.html')


# ================= 2. VIEWS LAPANGAN (PROTECTED) =================
def lapangan_view(request): 
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'lapangan/index.html')

def tambah_lapangan_view(request):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'lapangan/tambah.html')

def detail_lapangan_view(request, id):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'lapangan/detail.html')

def edit_lapangan_view(request, id):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'lapangan/edit.html')

def hapus_lapangan_view(request, id):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'lapangan/hapus.html')


# ================= 3. VIEWS BOOKING LAPANGAN (PROTECTED) =================
def booking_view(request): 
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'Boking_Lapangan/index.html')

def tambah_booking_view(request):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'Boking_Lapangan/tambah.html')

def detail_booking_view(request, id):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'Boking_Lapangan/detail.html')

def edit_booking_view(request, id):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'Boking_Lapangan/edit.html')

def hapus_booking_view(request, id):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'Boking_Lapangan/hapus.html')


# ================= 4. VIEWS ADMIN PANEL (PROTECTED) =================
def admin_view(request): 
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'admin/index.html')

def tambah_admin_view(request):
    if request.session.get("role") != "admin": return redirect("login")
    
    if request.method == "POST":
        form = UsersForm(request.POST)
        if form.is_valid():
            form.save() # Menyimpan data ke tabel Users secara otomatis
            messages.success(request, "Data berhasil ditambahkan!") # Mengirim sinyal teks hijau
            return redirect('tambah_admin') # Redirect ulang agar form bersih kembali
    else:
        form = UsersForm()
        
    return render(request, 'admin/tambah.html', {'form': form})

def detail_admin_view(request, id):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'admin/detail.html')

def edit_admin_view(request, id):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'admin/edit.html')

def hapus_admin_view(request, id):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'admin/hapus.html')


# ================= 5. VIEWS PEMBAYARAN (PROTECTED) =================
def pembayaran_view(request): 
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'pembayaran/index.html')

def tambah_pembayaran_view(request):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'pembayaran/tambah.html')

def detail_pembayaran_view(request, id):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'pembayaran/detail.html')

def edit_pembayaran_view(request, id):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'pembayaran/edit.html')

def hapus_pembayaran_view(request, id):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'pembayaran/hapus.html')


# ================= 6. VIEWS PEMILIK LAPANGAN (PROTECTED) =================
def pemilik_view(request): 
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'pemilik_lapangan/index.html')

def tambah_pemilik_view(request):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'pemilik_lapangan/tambah.html')

def detail_pemilik_view(request, id):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'pemilik_lapangan/detail.html')

def edit_pemilik_view(request, id):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'pemilik_lapangan/edit.html')

def hapus_pemilik_view(request, id):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'pemilik_lapangan/hapus.html')


# ================= 7. VIEWS LAPORAN TRANSAKSI (PROTECTED) =================
def laporan_view(request): 
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'laporan_transaksi/index.html')

def tambah_laporan_view(request):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'laporan_transaksi/tambah.html')

def detail_laporan_view(request, id):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'laporan_transaksi/detail.html')

def edit_laporan_view(request, id):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'laporan_transaksi/edit.html')

def hapus_laporan_view(request, id):
    if request.session.get("role") != "admin": return redirect("login")
    return render(request, 'laporan_transaksi/hapus.html')