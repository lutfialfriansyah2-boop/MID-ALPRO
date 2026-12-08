produk = ("Paket Kabel", 25000)
jumlah = 5

nama, harga = produk
subtotal = harga * jumlah

if subtotal >= 150000:
    diskon = 0.10 * subtotal
else:
    diskon = 0

bayar = subtotal - diskon

print("========= NOTA PEMBELIAN =========")
print(f"{'Nama Paket':<12}: {nama:<18}")
print(f"{'Jumlah':<12}: {jumlah:>18}")
print(f"{'Harga':<12}: {harga:>18.2f}")
print(f"{'Subtotal':<12}: {subtotal:>18.2f}")
print(f"{'Diskon':<12}: {diskon:>18.2f}")
print(f"{'Bayar':<12}: {bayar:>18.2f}")