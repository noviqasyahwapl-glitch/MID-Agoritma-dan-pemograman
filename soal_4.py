# Nama: [Noviqah Syahwa Putri Lumba]
# NIM: [22615013]
# Soal 4 - Antrean Konsultasi Mahasiswa

# ==================== DATA UJI A ====================
antrean = ["Andi", "Budi", "Citra"]
nama_baru = "Dinda"
nama_prioritas = "Eko"

antrean.append(nama_baru)
antrean.insert(0, nama_prioritas)
dilayani = antrean.pop(0)

print("PENGELOLA ANTREAN KONSULTASI - DATA A")
print("-" * 42)
print(f"Nama yang dilayani : {dilayani}")
print(f"Sisa antrean       : {antrean}")
print(f"Jumlah tersisa     : {len(antrean)} orang")
print(f"Dua nama terdepan  : {antrean[:2]}")

# ==================== DATA UJI B ====================
antrean = ["Fani", "Gilang", "Hana"]
nama_baru = "Indra"
nama_prioritas = "Joko"

antrean.append(nama_baru)
antrean.insert(0, nama_prioritas)
dilayani = antrean.pop(0)

print("\nPENGELOLA ANTREAN KONSULTASI - DATA B")
print("-" * 42)
print(f"Nama yang dilayani : {dilayani}")
print(f"Sisa antrean       : {antrean}")
print(f"Jumlah tersisa     : {len(antrean)} orang")
print(f"Dua nama terdepan  : {antrean[:2]}")
