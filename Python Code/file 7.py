var1 = None
var2 = None
var3 = None
x1 = None
x2 = None
x3 = None
siswa = []
while var1 != 'x':
    var1 = input('Nama Murid ')
    siswa.append(var1)
else:
    siswa.remove('x')
    print(f'''
          
         {siswa}
          
          ''')
    var2 = input('adakah yang mau kamu keluarkan? ')
    while var2 != 'x':
        var3 = input('Waduh, Siapa tuh? ')
        siswa.remove(var3)
        print(f'''
    okee, jadinya kayak gini yaa
              ''')
        print(f'''
              
            {siswa}
              
              ''')
        var2 = input('ada lagi? ')
    else:
        print(f'''
              terimakasih telah menggunakan jasa AzkaGaming321
              ''')
        print('hasil akhir : ', len(siswa))
        print(siswa)
        

x = int(input('siswa urutan ke berapa yang ingin kamu masukan data nya? '))
absen = x - 1
terpilih = siswa[absen]
print(f'Okee, Kamu memilih {terpilih}')

data_terpilih = {
        'nama' : terpilih
    }
while x1 != "x":
    x1 = str(input('kamu mau nambahin tentang apa nih? '))
    x2 = str(input('isinya apa aja nih? '))
    print(f'Dictionary {terpilih}')
    data_terpilih[x1] = x2

del data_terpilih['x']
print(data_terpilih)

while x3 != "x":
    x3 = input('bagian mana yang mau kamu hapus? ')
    if x3 != "x":
        del data_terpilih[x3]
    else:
        print(data_terpilih)




