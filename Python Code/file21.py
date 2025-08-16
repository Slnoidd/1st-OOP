tugas = []


y = 0
while True:
    z = input('Masuk Mode Editing? (y/n): ')
    if z == 'y':
        b = input(f' Masuk Mode? \n 1. Tambah Tugas \n 2. Hapus Tugas \n 3. Edit Tugas \n 4. Melihat Data \n 5. Membersihkan Tugas \n X. Keluar \n Pilih: ')
        if b == '5':
            l = input('Yakin Ingin Menghapus Semua Tugas? (y/n): ')
            if l == 'y':
                tugas.clear()
            else:
                break

        elif b == '1':
            x = None
            y = 0
            while x != '0':
                x = input('Tugas Hari Ini: ')
                tugas.append(x)
                y += 1
            else:
                tugas.pop()  
                print(f'Total Tugas: {len(tugas)}')

            y = 0
            d = 1
            while True:
                print('-----------------------------')
                print(d, tugas[y])
                d += 1
                y += 1
                if y == len(tugas):
                    break

        elif b == '4':
            j = len(tugas)
            if j == 0:
                print('Tidak Ada Tugas')
                continue
            else:
                y = 0
                d = 1
                while True:
                    print('-----------------------------')
                    print(d, tugas[y])
                    d += 1
                    y += 1
                    if y == j:
                        break
        elif b == '2':
            y = 0
            d = 1
            if len(tugas) == 0:
                print('\n Tidak Ada Tugas \n')
                exit()

            while True:
                print('-----------------------------')
                print(d, tugas[y])
                d += 1
                y += 1
                if y == len(tugas):
                    break

            while True:
                c = int(input('Tugas Mana Yang Mau Kamu Hapus? '))
                c -= 1
                k = tugas.pop(c)
                if c == ' ':
                        break
                y = 0
                d = 1
                while True:
                    if (len(tugas) == 0):
                        print('Tidak Ada Tugas')
                        exit()
                    print('-----------------------------')
                    print(d, tugas[y])
                    d += 1
                    y += 1
                    if y == len(tugas):
                        break

        elif b == '3':
            y = 0
            d = 1
            if len(tugas) == 0:
                print('Tidak Ada Tugas')
                break

            while True:
                print('-----------------------------')
                print(d, tugas[y])
                d += 1
                y += 1
                if y == len(tugas):
                    break

            while True:
                cc = int(input('Tugas Mana Yang Mau Kamu Edit? '))
                if c == 0:
                    break
                c -= 1
                print(tugas[c])
                tugas[c] = input('Tugas Baru: ')


        
                
            








