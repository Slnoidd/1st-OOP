import random


def game():
    angka = random.randint(1, 100)
    tebakan = 0
    angka_tebakan = None
    while angka_tebakan != angka:
        angka_tebakan = int(input('Tebak Angkamu: '))
        tebakan += 1
        if angka_tebakan > angka:
            print(f'''
                  kegeden le
                  ''')
        elif angka_tebakan < angka:
            print(f'''
              Keciliken le
              ''')
        else:
            print(f'''
                   
                   Congrats!!!! Kamu berhasil menebak angka {angka} dalam {tebakan} kali
                   
                   ''')
game()

