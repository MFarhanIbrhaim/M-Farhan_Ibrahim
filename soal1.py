# Program Menyimpan dan Membaca Biodata
# Nama file: biodata.py

# 1. Meminta input dari pengguna
nama = input("Masukkan Nama   : ")
nim = input("Masukkan NIM    : ")
prodi = input("Masukkan Prodi  : ")

# 2. Menyimpan data ke file biodata.txt
# Data disimpan dalam format: Nama,NIM,Prodi
with open("biodata.txt", "w") as file:
    file.write(f"{nama},{nim},{prodi}")

# 3. Membaca kembali data dari file biodata.txt
with open("biodata.txt", "r") as file:
    data = file.read()

# 4. Memisahkan data berdasarkan tanda koma
data_split = data.split(",")

# 5. Menampilkan hasil sesuai format yang diminta
print("\n=== Biodata Mahasiswa ===")
print("Nama  :", data_split[0])
print("NIM   :", data_split[1])
print("Prodi :", data_split[2])