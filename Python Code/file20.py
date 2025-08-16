judul = []
tahun = []
penulis = []
data = []
x = 0
y = 0
z = 0
a = None
b = None
c = None
d = int(input("Jumlah Buku: "))

while True:
    a = input("Judul Buku: ")
    b = input("Penulis Buku: ")
    c = input("Tahun Terbit Buku: ")
    y += 1
    data.extend([a, b, c])
    if y == d:
        break

print(data)
y = 1
d+=1
while True:
 
    print('-----------------------------')
    print(f'Nomer Urut   : {y}')
    print(f'Judul Buku   : {data[x]}')
    x += 1
    print(f'Nama Penulis : {data[x]}')
    x += 1
    print(f'Tahun Terbit : {data[x]}')
    x += 1
    print('-----------------------------')   
    print(' ')
    y += 1
    if y == d:
        break
