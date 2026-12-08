# Nama: [Noviqah Syahwa Putri Lumba]
# NIM: [22615013]
# Soal 1 - Kartu Peserta Praktikum

nama = input("Masukkan nama: ")
nim = input("Masukkan NIM: ")
kelas = input("Masukkan kelas: ")

# Membersihkan spasi dan mengatur format teks
nama = nama.strip().title()
nim = nim.strip()
kelas = kelas.strip().upper()

# Membuat kode peserta dari kelas dan tiga karakter terakhir NIM
kode = kelas + "-" + nim[-3:]

# Menampilkan data dengan label yang sejajar
print("\nKARTU PESERTA PRAKTIKUM")
print("-" * 32)
print(f"{'Nama':<12}: {nama}")
print(f"{'NIM':<12}: {nim}")
print(f"{'Kelas':<12}: {kelas}")
print(f"{'Kode Peserta':<12}: {kode}")
