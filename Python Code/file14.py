import random
x1 = 1
x2 = 0
x3 = 0
y1 = 0
y2 = 0
y3 = 0
z1 = 0
z2 = 0
z3 = 0
b =  0
5

def final():
    print(f'''
        {x1} {x2} {x3}
        {y1} {y2} {y3}
        {z1} {z2} {z3}
        ''')

while True:

    final()
    a = input('Kontrol: ')


    if a == 'w':
        b = 1
    elif a == 'a':
        b = 2
    elif a == 's':
        b = 3
    elif a == 'd':
        b = 4

    if a == 'henti':
        break

    #x1
    if x1 == 1:
        if b == 4:
            x2 = 1
            x1 = 0
        elif b == 3:
            y1 = 1
            x1 = 0

    #x2
    elif x2 == 1:
        if b == 2:
            x1 = 1
            x2 = 0
        elif b == 3:
            y2 = 1 
            x2 = 0
        elif b == 4: 
            x3 = 1
            x2 = 0

    #x3
    elif x3 == 1:
        if b == 2:
            x2 = 1
            x3 = 0
        elif b == 3:
            y3 = 1
            x3 = 0

    #y1
    elif y1 == 1:
        if b == 1:
            x1 = 1
            y1 = 0
        elif b == 3:
            z1 = 1
            y1 = 0
        elif b == 4:
            y2 = 1
            y1 = 0
    
    #y2
    elif y2 == 1:
        if b == 1:
            x2 = 1
            y2 = 0
        elif b == 2:
            y1 = 1
            y2 = 0
        elif b == 3:
            z2 = 1
            y2 = 0
        elif b == 4:
            y3 = 1
            y2 = 0
        
    #y3
    elif y3 == 1:
        if b == 1:
            x3 = 1
            y3 = 0
        elif b == 2:
            y2 = 1
            y3 = 0
        elif b == 3:
            z3 = 1
            y3 = 0

    #z1
    if z1 == 1:
        if b == 1:
            y1 = 1
            z1 = 0
        elif b == 4:
            z2 = 1
            z1 = 0

    #z2
    elif z2 == 1:
        if b == 1:
            y2 = 1
            z2 = 0
        elif b == 2:
            z1 = 1 
            z2 = 0
        elif b == 4: 
            z3 = 1
            z2 = 0

    #z3
    elif z3 == 1:
        if b == 1:
            y3 = 1
            z3 = 0
        elif b == 2:
            z2 = 1
            z3 = 0


    





