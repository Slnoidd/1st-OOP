import time
a = [1, 2, 3, 4, 5]
for b in a:
    print(f"For Loop1 = {b} ")



kumpulan_angka = [1, 2, 3, 4, 5]
panjang = len(kumpulan_angka)
for i in range(panjang):
    print(f"For Loop2 = {kumpulan_angka[i]}")



x = 0
angka = [1, 2, 3, 4, 5]
pjg = len(angka)
while x != pjg:
    print(f"While Loop = {angka[x]}")
    x+=1

#List Comprehension
data = ["Havoc", 13, "Slenoidd", 78, 9]
[print(f"Data = {i} " ) for i in data ]

#Enumerate
data = ["Havoc", 13, "Slenoidd", 78, 9]
for index,data in enumerate(data):
    print(f"Index = {index} Data = {data} ")


