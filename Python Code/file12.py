
import time
def While():
    x = 5
    d = 1
    while True:
        print('*'* d)
        d +=1 
        if d > x:
            x += 1
            break

def For():
    x = 5
    d = 1
    for i in range(x):
        print('*'* d)
        d+=1
    
def ForGanjil():
    x = 10
    d = 1
    for i in range (x):
        d += 1
        if d % 2 == 0:
            continue
        else:
            print('*'* d)

a = int(input('Berapa Banyak? '))
x = input('Subjeknya ')
b = 0
spasi = int(a / 2)
jarak = len(x)
print('Mulai')

while True:
    b += 1
    if b % 2 == 0:
        continue
    else:
        print(" " * spasi * jarak , x * b )
        spasi -= 1
    if b > a:
        spasi = 1
        break

while True:
    b -= 1
    if b % 2 == 0:
        continue
    else:
        print(" " * spasi * jarak , x * b )
        spasi += 1
    if b == 1:
        break





















    


    
