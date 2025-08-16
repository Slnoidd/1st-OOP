
rombel = []
while True:
    var1 = input("Masukkan nama siswa (atau 'x' untuk keluar): ")

    if var1 != "x":
        rombel.append(var1)
    else:
        urut = input('Urutkan nama siswa? (y/n): ')
        if urut == 'y':
            rombel.sort()
        break
y = 0
x = None
z = len(rombel)

while x != rombel[-1]:
    print(rombel[y])
    y += 1
    if y == z:
        break

y = 0
umur = []
kelamin = []
while True:
    a = int(input(f'Umur Siswa: {rombel[y]} '))
    umur.append(a)
    y += 1
    if y == z:
        break

y = 0

while True:
    b = input(f'Kelamin Siswa: {rombel[y]} ')
    kelamin.append(b)
    y += 1
    if y == z:
        break

var = 0
data = []
while True:
    data0 = (f'''
        Nomor Urut : {int(var)+ 1}
        Nama : {rombel[var]}
        Umur : {umur[var]}
        Kelamin : {kelamin[var]}
        ''')
    data.append(data0)

    var += 1
    if var == z:
        break

editnom = input('Mode Editing? (y/n) ')
while editnom == 'y':
    edit = int(input('Masukkan Nomor Urut yang ingin di edit: '))
    if edit <= len(data):
        print(data[edit - 1])
        nama = input('Nama: ')
        umur = int(input('Umur: '))
        kelamin = input('Kelamin: ')
        data[edit - 1] = (f'''
            Nomor Urut : {edit}
            Nama : {nama}
            Umur : {umur}
            Kelamin : {kelamin}
            ''')
        print(data[edit - 1])
    else:
        print('Nomor urut tidak valid.')
    editnom = input('Mode Editing? (y/n) ')











