from random import randint as rnd

pasif_skill = {
"Strength": 0,
"Dexterity": 0,
"Constitution": 0,
"Intelligence": 0,
"Wisdom": 0,
"Charisma": 0
}
print(""" 
      Selamat Datang

      Silahkan tentukan kekuatan anda!
      anda mempunya 80 poin, gunakanlah poin anda
      ubtuk meningkatkan status kekuatan anda, 
      semakin tinggi status anda, maka akan semakin kuat anda 
      di bagian tersebut.
      """)
while True:
    total_nilai_pasif_skill = 80
    for ronde in pasif_skill:
        x = int(input(f'Nilai {ronde} anda adalah : '))
        if x>total_nilai_pasif_skill:
            print("Anda melanggar peraturan, ulangi pengecekan identitas!")
            pasif_skill = {
            "Strength": 0,
            "Dexterity": 0,
            "Constitution": 0,
            "Intelligence": 0,
            "Wisdom": 0,
            "Charisma": 0
            }
            ulangi = True
            break
        else:
            pasif_skill[ronde] = x
            total_nilai_pasif_skill = total_nilai_pasif_skill - x
            print(f'Sisa Poin Anda : {total_nilai_pasif_skill}')
            ulangi = False
    print("selesai")

    if ulangi == True:
        pass
    else:
        break
exit
if total_nilai_pasif_skill > 0:
    while True:
        sisa_poin = input(f'''Wow, anda mempunyai sisa poin sebanyak {total_nilai_pasif_skill}, mau anda kemanakankah?
                        "Strength"
                        "Dexterity"
                        "Constitution"
                        "Intelligence"
                        "Wisdom"
                        "Charisma"
                            ''')
        if sisa_poin in pasif_skill:
            pasif_skill[sisa_poin] += total_nilai_pasif_skill
            break
        else:
            print("kami tidak mengerti maksudmu! ")
for dic in pasif_skill:
    print(f'{dic}, {pasif_skill[dic]}')

ras = ['Elf', 'Dwarf', 'Halfing', 'Human', ]

print("Setelah ini pilihlah Ras Karaktermu\n")
for rass in ras:
    print(f'+-{rass}')
print('')
while True:
    ras_karakter = input("Masukan Ras Karaktermu: ")
    if ras_karakter in ras:
        print(f'Selamat!  Kamu memilih untuk hidup sebagai {ras_karakter}')
        break
    else:
        print('Kami tidak mempunyai data tentang ras tersebut!')
    break

print(f""" 
      Biodata Karakter
      """)

for dic in pasif_skill:
    print(f'{dic}, {pasif_skill[dic]}')
print('')
print(f'Ras Karaktermu: {ras_karakter}')

"Strength"
"Dexterity"
"Constitution"
"Intelligence"
"Wisdom"
"Charisma"

if list(pasif_skill[1]) > list(pasif_skill[3]):
    data = 1
    if list(pasif_skill[3]) > list(pasif_skill[5]):
        data = 2
        if list(pasif_skill[5]) > list(pasif_skill[7]):
            data = 3
            if list(pasif_skill[7]) > list(pasif_skill[9]):
                data = 4
                if list(pasif_skill[9]) > list(pasif_skill[11]):
                    data = 5
                    if list(pasif_skill[11]) > list(pasif_skill[13]):
                        data = 6
print()
print(data)