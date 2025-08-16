import random
import time 

def awal1():
    global deposito
    print("""
          Selamat Datang di Judi Berkelas
          """)
    deposito = int(input("Masukkan Nominal Deposito "))
def awal2():
    global mode
    global deposit2
    global deposito
    mode = int(input(f'''Silahkan Pilih Bet
                 1. Gacor 1
                 2. Gacor 2
                 3. Gacor 3
                 4. Gacor 4
            Total Saldo = {deposito}
            Saya Ingin Masuk Mode Gacor : '''))
    deposit2 = int(input('Masukkan Taruhanmu '))
    deposito = deposito - deposit2    
    print(' ')
    print('---------------------------------------------------------------------')
    print(f''' 
          Anda Masuk Mode Gacor {mode}, 
          dengan bet sebanyak {deposit2}, Sisa uang anda tinggal {deposito}
          ''')
    if deposito < 0:
        print("Sebaiknya Jangan Sampai Kalah, Kamu Berhutang Padaku!")
    print('---------------------------------------------------------------------')
    time.sleep(3)

def system(mode):
    subjek = ['ayam', 'pisang', 'keju']
    global data
    global subjek_baru
    data = []
    subjek_baru = []
    z = len(subjek)-1
    for xx in range(0, mode):
        y = random.randint(0,z)
        data.append(y)
        a = subjek[y]
        subjek_baru.append(a)
        for x in range(0, mode+2):
            yy = random.randint(0,z)
            print(' ')
            time.sleep(0.5)
            print(subjek[yy])
            print(' ')
        print("------------------")
        print(f"Barang ke{xx+1} = {a}")
        print("------------------")
    time.sleep(2)
    print(' ')
    print("Barang Yang Anda Dapatkan: ")
    print(subjek_baru)
    
def penentuan():
    global kondisi
    x = len(subjek_baru)
    a = 0
    b = 1
    for x in range(0,x-1):
        if subjek_baru[a] == subjek_baru[b]:
            a +=1
            b+=1
            kondisi = 1
        else:
            kondisi = 0
            break

def menang(taruhan):
    global deposito
    global deposit2
    deposit2 = deposit2*taruhan
    deposito += deposit2
    print("-----------------------------------")
    print('Selamat, Zeus Sedang Memberkatimu!')
    print("-----------------------------------")

def kalah():
    global deposit2
    print("-----------------------------------")
    print('Zeus Sedang Marah, Coba Lagi!')
    print("-----------------------------------")

while True:
    awal1()
    while True:
        if deposito < 0:
            print('===========================================')
            print('KAMI AKAN MENDATANGI RUMAHMU, BAJINGANN!!!!')
            print('===========================================')   
            time.sleep(2)
            break 
        if deposito == 0:
            print('=================')
            print('KAMU BANGKRUT!!!')
            print('=================')
            time.sleep(2)
            break
        awal2()
        while True:
            input("Ketik Mulai Untuk Memulai System ")
            system(mode+2)
            penentuan()
            if kondisi == 1:
                menang(mode+1)
            elif kondisi == 0:
                kalah()
            time.sleep(2)
            print(f'Total Uangmu = {deposito}')
            time.sleep(5)
            break





    




    
