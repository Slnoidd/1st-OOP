
a = 20
b = 0
spasi = int(a / 2)
while b < a:
    b += 1
    if b % 2 == 0:
        continue
    else:
        print(" " * spasi , '+' * b )
        spasi -= 1

while True:
    b -= 1
    if b % 2 == 0:
        continue
    else:
        print(" " * spasi , '+' * b )
        spasi += 1
    if b == 0:
        break




















    


    
