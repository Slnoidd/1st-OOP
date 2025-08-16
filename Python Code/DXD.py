from random import randint as rnd
import time 
strength = """
Engkau adalah pilar yang menahan dunia. 
Dalam setiap ayunanmu, ada keberanian dan keteguhan yang tak tergoyahkan. 
Saat yang lain mundur karena beban, engkau maju dan mengangkatnya sendirian.
"""
dexterity = """
Gerakanmu seperti angin—cepat, tepat, dan tak terduga. 
Ketika yang lain masih berpikir, engkau sudah bertindak. 
Dalam keheningan langkahmu, ada keindahan yang mematikan dan efisiensi yang memesona.
"""
constitution = """
Engkau adalah perisai hidup, tak tergoyahkan oleh waktu ataupun luka. 
Saat badai datang, engkau berdiri. 
Dalam ketabahanmu, dunia menemukan harapan untuk terus bertahan.
"""
intelligence = """
Dari benakmu lahir ide-ide yang mengubah dunia. 
Engkau menjelajahi pemikiran seperti seorang penjelajah melintasi galaksi. 
Bukan hanya tahu, engkau memahami—dan dari pemahamanmu, lahir kebijaksanaan dan kemajuan.
"""
wisdom = """
Engkau tak hanya melihat apa yang ada, tetapi juga apa yang seharusnya. 
Dalam diam, engkau bicara lebih banyak dari seribu suara. 
Orang datang padamu bukan hanya untuk jawaban, tapi untuk makna.”
"""
charisma = """
Dengan satu senyuman, engkau menyalakan semangat. 
Dengan satu kata, engkau menggerakkan hati yang beku. 
Kehadiranmu bukan sekadar terlihat—ia dirasakan, diingat, dan dirindukan.
"""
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


kekuatan = 0
variabel_terbesar = max(pasif_skill, key=pasif_skill.get)
def pasif_skill():

    if variabel_terbesar == "Strength":
        a = 1
    elif variabel_terbesar == "Dexterity":
        a = 2
    elif variabel_terbesar == "Constitution":
        a = 3
    elif variabel_terbesar == "Intelligence":
        a = 4
    elif variabel_terbesar == "Wisdom":
        a = 5
    elif variabel_terbesar == "Charisma":
        a = 6
    return a

a = pasif_skill()
match a:
    case 1:
        print(strength) 
    case 2:
        print(dexterity) 
    case 3:
        print(constitution) 
    case 4:
        print(intelligence) 
    case 5:
        print(wisdom) 
    case 6:
        print(charisma) 
    
input("Tekan Enter untuk Memulai Perjalananmu!\n")

def animate_line(text, delay=0.08):
    for c in text:
        print(c, end='', flush=True)
        time.sleep(delay)
    print()

kalimat =  [
          ("             di Puncak Arkanis", 0),
          ("        Prolog: Peta yang Tersembunyi", 2),
          ("""
Di sudut dunia yang terlupakan, tersembunyi di balik pegunungan dan kabut, 
Desa Miren—tempat di mana waktu berjalan lambat dan cerita lama tetap hidup dalam bisikan malam. 
Di sana tinggal Kael, seorang pemuda yatim yang menjaga perpustakaan desa, 
warisan terakhir ayahnya yang dulu adalah seorang penjelajah legendaris.
           """, 6),
          ("""
Suatu malam, saat Kael sedang menyusun ulang kitab-kitab tua, sebuah gulungan peta jatuh dari celah rak batu. 
Peta itu tidak biasa—kertasnya bersinar samar, dan tinta hitamnya menampilkan jalur menuju Gunung Arkanis, 
yang oleh banyak orang dianggap mitos, tempat “Cermin Waktu” tersegel.
            """, 20),
          ]


start_time = time.time()
for line, lyric_time in kalimat:
    while time.time() - start_time < lyric_time:
        time.sleep(0.1)
    animate_line(line, delay=0.06)






