# SampahCuan App

Aplikasi berbasis web untuk **SampahCuan** - sebuah platform yang mengintegrasikan pengelolaan sampah, sistem poin/reward, dan transaksi keuangan. Proyek ini dikembangkan dengan HTML, CSS, JavaScript, dan Python.

---

## 📋 Daftar Fitur Lengkap

### 1. **Splash Screen** (`pages/splash_screen/`)
   - Layar pembuka/loading aplikasi
   - [Screenshot](pages/splash_screen/screen.png)

### 2. **Login Screen** (`pages/login_screen/`)
   - Halaman autentikasi pengguna
   - [Screenshot](pages/login_screen/screen.png)

### 3. **Home Dashboard** (`pages/home_dashboard/`)
   - Halaman utama setelah login
   - Menampilkan ringkasan informasi pengguna
   - [Screenshot](pages/home_dashboard/screen.png)

### 4. **Setor Sampah** (`pages/setor_sampah/`)
   - Fitur untuk menyetorkan sampah
   - Pencatatan jenis dan berat sampah
   - [Screenshot](pages/setor_sampah/screen.png)

### 5. **Profil & Ranking** (`pages/profil_ranking_horizontal_ranking/`)
   - Menampilkan profil pengguna dan peringkat komunitas
   - Sistem ranking berdasarkan kontribusi pengguna
   - [Screenshot](pages/profil_ranking_horizontal_ranking/screen.png)

### 6. **Riwayat Transaksi** (`pages/riwayat_transaksi/`)
   - Daftar riwayat setor sampah dan transaksi poin
   - [Screenshot](pages/riwayat_transaksi/screen.png)

### 7. **Saldo/Wallet** (`pages/saldo_wallet/`)
   - Menampilkan saldo poin atau kredit pengguna
   - [Screenshot](pages/saldo_wallet/screen.png)

### 8. **Tukar Poin ke Uang** (`pages/tukar_poin_ke_uang/`)
   - Fitur konversi poin menjadi uang tunai
   - [Screenshot](pages/tukar_poin_ke_uang/screen.png)

### 9. **Jadwal Pengambilan** (`pages/jadwal_pengambilan/`)
   - Menampilkan jadwal pengambilan sampah
   - [Screenshot](pages/jadwal_pengambilan/screen.png)

### 10. **Chat dengan Petugas** (`pages/chat_petugas/`)
   - Layanan chat real-time dengan petugas aplikasi
   - [Screenshot](pages/chat_petugas/screen.png)

### 11. **Eco Wealth Ethos** (`pages/eco_wealth_ethos/`)
   - Informasi filosofi dan misi aplikasi
   - [Lihat Design](pages/eco_wealth_ethos/DESIGN.md)

---

## 🗂️ Struktur Proyek

```
stitch_fix_sampahcuan_app/
├── index.html                          # Halaman utama
├── app.js                              # Logika JavaScript utama
├── README.md                           # Dokumentasi proyek
├── .gitignore                          # Konfigurasi Git ignore
├── assets/
│   └── admin_avatar.png               # Avatar admin
├── pages/                              # Halaman fitur aplikasi
│   ├── splash_screen/
│   ├── login_screen/
│   ├── home_dashboard/
│   ├── setor_sampah/
│   ├── profil_ranking_horizontal_ranking/
│   ├── riwayat_transaksi/
│   ├── saldo_wallet/
│   ├── tukar_poin_ke_uang/
│   ├── jadwal_pengambilan/
│   ├── chat_petugas/
│   └── eco_wealth_ethos/
└── scripts/                            # Skrip Python untuk update
    ├── add_global_modals.py           # Tambah modal global
    ├── add_logout_modal.py            # Tambah modal logout
    ├── add_top10_modal.py             # Tambah modal top 10 ranking
    ├── add_withdrawal.py              # Fitur penarikan dana
    ├── append_logout.py               # Append logout handler
    ├── build.py                       # Build script
    ├── move_edukasi.py                # Pindahkan konten edukasi
    ├── update_avatar.py               # Update avatar pengguna
    ├── update_chat_html.py            # Update tampilan chat
    ├── update_chat_logic.py           # Update logika chat
    ├── update_modal.py                # Update modal
    ├── update_profile_html.py         # Update profil HTML
    ├── update_ranking_avatars.py      # Update avatar ranking
    ├── update_ranking_html.py         # Update ranking HTML
    └── update_riwayat.py              # Update riwayat transaksi
```

---

## 🚀 Cara Menjalankan

### 1. **Menggunakan Live Server (VS Code)**
   - Install ekstensi "Live Server" di VS Code
   - Klik kanan pada `index.html` → "Open with Live Server"
   - Aplikasi akan terbuka di browser secara otomatis

### 2. **Menggunakan Server Lokal Python**
   ```bash
   python -m http.server 8000
   ```
   - Kemudian buka `http://localhost:8000` di browser

### 3. **Direct Browser (File Local)**
   - Buka folder proyek di file explorer
   - Double-click pada `index.html` (mungkin ada batasan CORS untuk fitur tertentu)

---

## 🔧 Skrip Bantuan Python

File-file Python di folder `scripts/` adalah automation tools untuk memperbarui UI:

- **Modal dan UX**: `add_global_modals.py`, `add_logout_modal.py`, `add_top10_modal.py`
- **Fitur Transaksi**: `add_withdrawal.py` (fitur penarikan dana)
- **Update Konten**: `update_*.py` (update berbagai halaman dan komponen)
- **Build**: `build.py` (build automation script)

---

## 📚 Teknologi yang Digunakan

- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Backend Support**: Python (untuk automation & update scripts)
- **Asset Management**: PNG images untuk screenshots dan avatar

---

## 👨‍💼 Pembuat

- **Nama**: Iqbal Maulana Hakim  
- **NPM**: 42230140
- **Repository**: [GitHub](https://github.com/balmlnn/Iqbal-Maulana-Hakim-42230140-)

---

## 📝 Catatan untuk Dosen/Reviewer

1. **Lihat semua halaman** di folder `pages/` - setiap halaman punya `screen.png` untuk preview
2. **Logika aplikasi** ada di `app.js` dan halaman individual di folder `pages/`
3. **Automation scripts** di folder `scripts/` untuk memudahkan update konten dan UI
4. **Struktur proyek** sudah terorganisir dengan baik untuk memudahkan navigasi dan maintenance

---

## 📞 Kontak & Support

Untuk pertanyaan atau issue, silakan hubungi melalui:
- Repository GitHub: https://github.com/balmlnn/Iqbal-Maulana-Hakim-42230140-
- Chat dengan petugas melalui fitur Chat di aplikasi

---

**Last Updated**: April 2026
