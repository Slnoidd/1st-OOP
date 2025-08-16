

# BATASS 
x = float(input('angka pertama :'))
y = float(input('angka kedua : '))
z = input(f'''
          Mau pake mode apa nih
          1. Tambah ("+")
          2. Kurang ("-")
          3. Kali   ("x")
          4. Bagi   ("/")
          ''')

if z == "+":
   a = x + y
elif z == "-":
    a = x - y
elif z == "x":
    a = x * y
elif z == "/":
    a = x / y
else:
    z = input(f'''Tolong Masukan Perintah Yang Benar
                        1. Tambah ("+")
                        2. Kurang ("-")
                        3. Kali   ("x")
                        4. Bagi   ("/")
              ''')
    
print(a)

