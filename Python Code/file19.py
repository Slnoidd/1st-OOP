data = []
datapenulis =[]
datajudul = []
datatahun = []
y = 0
x = 0
z = 0
jumlah = int(input("Jumlah Buku : "))
if jumlah <= 0:
    print("Jumlah buku harus lebih dari 0")
else:
    while True:
        judul = input('Judul Buku ')
        penulis = input('Penulis Buku ')
        tahun = input('Tahun Terbit Buku ')
        datajudul.append(judul)
        datapenulis.append(penulis)
        datatahun.append(tahun)
        y += 1
        if y == jumlah:
            break
    
X = 1
print('-----------------------------')
for i in range(y):
    print(f'Nomer Urut   : {int(x)+1}')
    print(f'Judul Buku   : {datajudul[x]}')
    print(f'Nama Penulis : {datapenulis[x]}')
    print(f'Tahun Terbit : {datatahun[x]}')
    print('-----------------------------')
    x +=1























