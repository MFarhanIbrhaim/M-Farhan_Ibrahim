Sistem Manajemen Data Mahasiswa
Program Python untuk mengelola data biodata dan nilai mahasiswa dengan fitur penyimpanan ke file teks.

📋 Daftar Program
biodata.py - Program penyimpanan dan pembacaan biodata mahasiswa

modul_biodata.py - Program dengan fungsi utama untuk mengelola biodata (mengimpor dari biodata.py)

rekap_nilai.py - Program input dan rekap nilai mahasiswa

📁 Deskripsi File
1. biodata.py
Program sederhana untuk menyimpan dan membaca biodata mahasiswa ke/dari file teks.

Fitur:

Input biodata: Nama, NIM, Prodi

Penyimpanan ke file biodata.txt dalam format CSV

Pembacaan dan tampilan data dari file

Format penyimpanan:

text
Nama,NIM,Prodi
2. modul_biodata.py
Program yang mengimpor data dari biodata.py dan menambahkan fitur pencatatan waktu.

Fitur:

Mengimpor variabel dari biodata.py

Menyimpan data dengan timestamp

Menambahkan data ke file biodata.txt (append mode)

Format penyimpanan:

text
Nama: [nama]
NIM: [nim]
Prodi: [prodi]
Data diakses pada tanggal [tanggal] dan pada jam [waktu]
3. rekap_nilai.py
Program untuk menginput dan merekap nilai mahasiswa.

Fitur:

Input jumlah mahasiswa

Input data setiap mahasiswa (nama, nilai tugas, UTS, UAS)

Perhitungan rata-rata nilai

Penyimpanan ke file rekapnilai.txt

Tampilan data dalam format tabel

Pencatatan waktu penyimpanan

Format penyimpanan:

text
[nama], [tugas], [uts], [uas]
Data disimpan pada tanggal [tanggal] dan pada jam [waktu]
🚀 Cara Menjalankan
Prasyarat
Python 3.x sudah terinstall

Langkah-langkah
Menjalankan biodata.py:

bash
python biodata.py
Menjalankan modul_biodata.py:
Pastikan biodata.py dan modul_biodata.py berada di direktori yang sama

bash
python modul_biodata.py
Menjalankan rekap_nilai.py:

bash
python rekap_nilai.py
📊 Format Output
biodata.py
text
=== Biodata Mahasiswa ===
Nama  : [nama]
NIM   : [nim]
Prodi : [prodi]
modul_biodata.py
text
Nama: [nama]
NIM: [nim]
Prodi: [prodi]
Data diakses pada tanggal [YYYY-MM-DD] dan pada jam [HH:MM]
rekap_nilai.py
text
=== Rekap Nilai Mahasiswa ===
Nama                 Tugas     UTS       UAS       Rata2
[nama]              [nilai]   [nilai]   [nilai]   [rata-rata]
⚙️ Struktur Kode
biodata.py
Input data dari pengguna

Penyimpanan ke file (biodata.txt)

Pembacaan dari file

Pemisahan data dengan split()

modul_biodata.py
Mengimpor modul biodata.py sebagai soal1

Menggunakan library datetime untuk timestamp

Menyimpan data dengan format yang lebih terstruktur

rekap_nilai.py
Input dinamis berdasarkan jumlah mahasiswa

Perhitungan rata-rata nilai

Validasi format data

Tampilan tabel dengan formatting

💾 File Output
biodata.txt - Menyimpan data biodata mahasiswa

rekapnilai.txt - Menyimpan data nilai mahasiswa

⚠️ Catatan Penting
biodata.py menggunakan mode "w" (write) yang akan menimpa file setiap kali dijalankan

modul_biodata.py menggunakan mode "a" (append) yang akan menambahkan data ke file

rekap_nilai.py menggunakan mode "w" untuk data nilai dan "a" untuk log waktu

Pastikan semua file Python berada dalam direktori yang sama

Program akan membuat file teks otomatis jika belum ada

🛠️ Error Handling
Program rekap_nilai.py sudah dilengkapi dengan error handling untuk:

Data dengan format tidak valid

Baris kosong dalam file

Konversi tipe data

📝 Contoh Penggunaan
Input biodata.py:
text
Masukkan Nama   : John Doe
Masukkan NIM    : 12345678
Masukkan Prodi  : Teknik Informatika
Input rekap_nilai.py:
text
Masukkan jumlah mahasiswa: 2
Masukan nama mahasiswa ke-1: John Doe
Nilai Tugas John Doe: 85
Nilai UTS John Doe: 78
Nilai UAS John Doe: 82
...
📄 Lisensi
Program ini dibuat untuk keperluan edukasi dan dapat dimodifikasi sesuai kebutuhan.

Dibuat dengan Python 🐍 | Library: datetime
