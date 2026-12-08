nama = input("Nama  : ")
nim = input("NIM   : ")
kelas = input("Kelas : ")

nama = nama.strip().title()
kelas = kelas.strip().upper()
kode = kelas + "-" + nim[-3:]

print("\n=== KARTU PESERTA PRAKTIKUM ===")
print(f"{'Nama':<13}: {nama}")
print(f"{'NIM':<13}: {nim}")
print(f"{'Kelas':<13}: {kelas}")
print(f"{'Kode Peserta':<13}: {kode}")
print("================================")