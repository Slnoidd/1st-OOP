import random
import time
deposito = input("Masukkan Saldo Awal: ")

dana_awal = input(f'deposito = {deposito}, Berapa banyak dana yang mau kamu masukan? ')
def menang(X):
    dana_akhir = dana_awal*X
    deposito += dana_akhir
    print(f'Selamat Anda Menang, Total Saldo Anda Ada Sebanyak {deposito}')
    return dana_akhir

def kalah(X):
    dana_awal = 0
    print('Maaf anda kalah, Coba lagi lain kali')

nama = input("Masukkan Nama ")
data = []
subjek = ['apel', 'mangga', 'anggur', 'pisang', 'pir']

mode = int(input('''Mau Seberapa Susah :
                 Mode 1 : Gacor 2 kali lipat
                 Mode 2 : Gacor 3 kali lipat
                 Mode 3 : Gacor 4 kali lipat
                 Mode 4 : Gacor 5 kali lipat
                 '''))
z = []
data_nomor = []
match mode:
    case 1:
        z = []
        data_nomor = []
        for x in range(0,3):
            time.sleep(0.1)
            x = random.randint(0, len(subjek)-1)
            data_nomor.append(x)
            y = subjek[x]  
            z.append(y)
            print(y)

        print(z)
        print(data_nomor)

        if len(data_nomor) == 3:
            menang(2)
        else:
            kalah()
    case 2:
        z = []
        data_nomor = []
        for x in range(0,4):
            time.sleep(0.1)
            x = random.randint(0, len(subjek)-1)
            data_nomor.append(x)
            y = subjek[x]  
            z.append(y)
            print(y)

        print(z)
        print(data_nomor)

        if len(data_nomor) == 4:
            menang(3)
        else:
            kalah()
