# Nama: [Noviqah Syahwa Putri Lumba]
# NIM: [22615013]
# Soal 2 - Nota Pembelian Paket Praktikum

# Nama dan harga produk disimpan dalam tuple
nama_produk = input("Masukkan nama paket: ")
harga_produk = float(input("Masukkan harga paket: Rp"))
produk = (nama_produk, harga_produk)
jumlah = int(input("Masukkan jumlah pembelian: "))

nama_paket, harga = produk
subtotal = harga * jumlah

# Diskon 10% diberikan jika subtotal minimal Rp150.000
if subtotal >= 150000:
    diskon = 0.10 * subtotal
else:
    diskon = 0

bayar = subtotal - diskon

# Menampilkan nota dengan kolom rapi dan dua angka desimal
print("\nNOTA PEMBELIAN PAKET PRAKTIKUM")
print("-" * 48)
print(f"{'Nama Paket':<18}: {nama_paket:<20}")
print(f"{'Jumlah':<18}: {jumlah:>20d}")
print(f"{'Harga':<18}: Rp{harga:>18,.2f}")
print(f"{'Subtotal':<18}: Rp{subtotal:>18,.2f}")
print(f"{'Diskon':<18}: Rp{diskon:>18,.2f}")
print(f"{'Bayar':<18}: Rp{bayar:>18,.2f}")

