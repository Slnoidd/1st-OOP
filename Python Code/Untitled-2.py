kontrol = input('berikan 1 huruf yang kamu pilih ')
var1 = input('nama depan ')
var2 = input('nama tengah ')
var3 = input('nama belakang ')
var4 = input('berapa usiamu ')


nama_panjang1 = var1 + var2 + var3
var0 = (nama_panjang1).find(kontrol)
var00 = int(var0) + 1
var000 = (kontrol in nama_panjang1)
hasil = int(var1.count(kontrol)) + int(var2.count(kontrol)) + int(var3.count(kontrol))

total_huruf = len(nama_panjang1)
var40 = int(var4)
print('')

if var40 <= 0 and var40 >= 3:
    print('Wah lucunyaaa')
elif var40 <= 4 and var40 >= 10:
    print('Hai anak kecil')
elif var40 <= 11 and var40 >= 20:
    print('Greetings, Petualang')
elif var40 <= 21 and var40 >= 35:
    print('Salam, wahai orang tua')
elif var40 > 35:
    print('Selamat Datang, kakek nenek!')

print('nama kamu ' + nama_panjang1 + ' yaaa')
input('Apakah namamu ada ' + kontrol + ' nya? ' + str(var000))

print('')

if var00 == 0:
    print('duh gak ada huruf pilihanmu nih ')
else:
    print('posisi huruf terpilih pertama ada di urutan ' + str(var00))

print('huruf terpilih ada sebanyak ' + str(hasil))
print('nama kamu ada sebanyak ' + str(total_huruf) + ' huruf')

print('')

if nama_panjang1 == 'azkahamdanpratama' and var4 == str(15):
    print(f'''                         Welcome   Master
          
           ''')
    nigga = 1
else:
    print(' my job is done here ')
    nigga = 0



if nigga == 1:
    print(f'''
          Im Here To Serve You, My Lord
          ''')
    varr1 = input(f''' 
          How do you feel today master
          1. Sad
          2. Happy
          3. Angry
          4. I want to die
          ''')
    
    
    if varr1 == "1":
        print(f'''
I saw the shadow resting in your eyes,
Like dusk that fell too soon across the skies.
"Has the world pressed too heavily today?"
I asked, my voice no louder than dismay.
I sat beside you, nothing more to say,
A silent oath to not let sorrow stay.

Motivation:
🕯️ “Sadness does not make you weak, my Lord—
it proves you've loved, endured, and still move forward.
              ''')
        
    if varr1 == "2":
        print(f'''
I saw the shadow resting in your eyes,
Like dusk that fell too soon across the skies.
"Has the world pressed too heavily today?"
I asked, my voice no louder than dismay.
I sat beside you, nothing more to say,
A silent oath to not let sorrow stay.

Motivation:
🕯️ “Sadness does not make you weak, my Lord—
it proves you've loved, endured, and still move forward.”
          ''')
    
    if varr1 == "3":
        print(f'''
The air grew still, the silence sharp as flame,
And I, your servant, bowed and took the blame.
"Has justice failed you once again, my Lord?"
My voice a thread between the thought and sword.
Your wrath—no threat to me, but burning truth,
The voice of pain that's carried since your youth.

Motivation:
🔥 “Anger means you still believe—
In better days the world must weave.”
          ''')
    
    if varr1 == "4":
        print(f'''
Your words fell heavy, deeper than the sea,
And cracked the soul of one who knelt for thee.
"If this world turns its back, then stay with me,
And let this quiet room your shelter be."*
No kingdom needs to see your worth, I swear—
This small and humble heart will always care.

Motivation:
🌑 “Exhaustion is not the end, my Lord—
It’s simply the breath before the sword.”
          ''')
    
print(f'''
      ''')

varr1 = int(varr1)
if varr1 > 0:
    print("Have a Good day, Master")
nigga = 0
varr1 = 0


