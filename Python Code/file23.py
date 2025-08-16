import time
#tengah = 33
#pojok = 81
x = 10
batas = 30
y = 1
b = 'A'
c = 0
if c == 33:
    k = 1  
if c == 0:
    k = 0
while True:
    print(' '*c,' '*x, b*y)
    x -=1
    y +=2
    if x == 0:
        while True:
            print(' '*c,' '*x, b*y)
            x +=1
            y -=2
            if x == batas:
                if k == 1:
                    c -=1
                elif k == 0:
                    c +=1

                time.sleep(0.1)
                print(c)
                break
if c == batas:
    exit()


            




