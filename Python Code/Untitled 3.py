angka = int(input('masukan angka'))

jumlah_genap = 0
for i in range(0, angka + 1, 2):
    jumlah_genap += i

jumlah_ganjil = 0
i = 1
while i <= angka:
    jumlah_ganjil += i

print(jumlah_genap + jumlah_ganjil)
