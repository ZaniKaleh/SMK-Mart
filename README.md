# SMK Mart

SMK Mart adalah aplikasi kasir berbasis teks yang dibuat dengan Python. Aplikasi ini menyediakan fitur untuk mengelola akun, barang, stok, transaksi, serta laporan penjualan dan laba.

## Persyaratan

- Python 3.10 atau lebih baru
- Windows, karena program menggunakan modul `msvcrt` untuk membaca kata sandi

## Menjalankan Program

1. Unduh atau salin seluruh berkas proyek ke komputer.
2. Buka terminal pada folder proyek.
3. Jalankan perintah berikut:

   ```bash
   python Main.py
   ```

4. Masuk memakai akun yang telah tersedia pada `User.txt`.
5. Pilih menu sesuai peran akun: admin, kasir, atau pengelola gudang.

## Panduan Penggunaan

### Admin

Admin dapat mengelola akun melalui menu manajemen pengguna. Admin juga dapat membuka menu kasir dan gudang, membuat laporan penjualan berdasarkan tanggal, serta melihat perhitungan laba harian.

### Pengelola Gudang

Gunakan menu data barang untuk menampilkan daftar secara urut A sampai Z, urut Z sampai A, atau menurut kategori. Menu kelola barang dapat digunakan untuk mengubah nama, harga jual, dan stok minimum. Stok dapat ditambah atau dikurangi. Barang baru dapat didaftarkan, barang yang dinonaktifkan dapat dipulihkan, dan barang juga dapat dihapus.

### Kasir

Kasir dapat mencari barang memakai nama atau ID, atau memilih barang dari daftar. Masukkan jumlah yang dibeli untuk menambahkannya ke keranjang. Jumlah barang di keranjang dapat dikurangi sebelum pembayaran. Masukkan uang tunai pelanggan untuk menghitung kembalian dan menyimpan transaksi.

## Fitur

- Login dengan hak akses sesuai peran pengguna.
- Pengelolaan akun: melihat, menambah, mengedit, menonaktifkan, dan memulihkan akun.
- Pengelolaan barang, kategori, harga jual, stok, serta batas stok minimum.
- Tampilan barang menurut kategori dan pengurutan nama.
- Pencarian barang memakai nama atau ID.
- Keranjang belanja dengan penghitungan subtotal dan total.
- Pemeriksaan ketersediaan stok saat penjualan.
- Pembayaran tunai, penghitungan kembalian, dan tampilan struk.
- Pencatatan transaksi dan rincian stok pada berkas teks.
- Laporan penjualan serta perhitungan laba berdasarkan tanggal.

## Berkas Data

- `User.txt`: akun pengguna.
- `Stok.txt`: daftar barang, kategori, stok, harga, stok minimum, dan status barang.
- `Kategori.txt`: nama kategori beserta kode ID barang.
- `Ditelstok.txt`: rincian penambahan stok dan harga modal.
- `Laporan.txt`: catatan transaksi.
- `Laba.txt`: hasil perhitungan laba.

## Catatan

Program menyimpan data langsung ke berkas teks di folder proyek. Simpan salinan cadangan berkas data secara berkala. Kata sandi akun yang disimpan program menggunakan hash.
