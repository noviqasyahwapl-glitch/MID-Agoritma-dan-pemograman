# Nama: [Noviqah Syahwa Putri Lumba]
# NIM: [22615013]
# Soal 5 - Arsip Peserta Praktikum

# Data uji A. Ganti data berikut dengan data uji B untuk pengujian kedua.
nama_file = "peserta_praktikum.txt"

# ==================== DATA UJI A ====================
peserta_awal = ["Ayu", "Budi", "Citra"]
peserta_baru = "Dinda"

# Menulis tiga nama awal, satu nama untuk setiap baris
teks_awal = "\n".join(peserta_awal) + "\n"
with open(nama_file, "w", encoding="utf-8") as file:
    file.write(teks_awal)

# Menambahkan peserta baru
with open(nama_file, "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")

# Membaca dan menampilkan seluruh isi file
with open(nama_file, "r", encoding="utf-8") as file:
    isi_file = file.read()

print("ARSIP PESERTA PRAKTIKUM - DATA A")
print("-" * 38)
print(isi_file, end="")

# ==================== DATA UJI B ====================
peserta_awal = ["Eko", "Fani", "Gilang"]
peserta_baru = "Hana"

# Mode w memulai ulang file untuk pengujian B, sesuai instruksi soal
teks_awal = "\n".join(peserta_awal) + "\n"
with open(nama_file, "w", encoding="utf-8") as file:
    file.write(teks_awal)

# Menambahkan peserta baru
with open(nama_file, "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")

# Membaca dan menampilkan seluruh isi file
with open(nama_file, "r", encoding="utf-8") as file:
    isi_file = file.read()

print("\nARSIP PESERTA PRAKTIKUM - DATA B")
print("-" * 38)
print(isi_file, end="")

