# Nama: [Noviqah Syahwa Putri Lumba]
# NIM: [22615013]
# Soal 3 - Rekap Nilai Praktikum


def rekap_nilai(data, judul):
    total = 0

    print(f"\n===== REKAP NILAI {judul} =====")
    print("-" * 55)
    print(f"{'Nama':<12}{'Tugas':>10}{'Kuis':>10}{'Nilai Akhir':>15}")
    print("-" * 55)

    for nama, tugas, kuis in data:
        akhir = (0.60 * tugas) + (0.40 * kuis)
        total += akhir

        print(f"{nama:<12}{tugas:>10.2f}{kuis:>10.2f}{akhir:>15.2f}")

    rata = total / len(data)

    print("-" * 55)
    print(f"{'Rata-rata kelas:':<32}{rata:>15.2f}")
    print("-" * 55)


# Data Uji A
data_A = [
    ("Ayu", 80, 90),
    ("Budi", 75, 85),
    ("Citra", 90, 88)
]

# Data Uji B
data_B = [
    ("Dinda", 100, 90),
    ("Eko", 60, 70),
    ("Fani", 85, 75)
]

# Menampilkan kedua hasil pengujian
rekap_nilai(data_A, "DATA A")
rekap_nilai(data_B, "DATA B")
