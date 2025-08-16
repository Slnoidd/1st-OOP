from time import sleep as sl
with open(r'C:\Users\ASUS\Desktop\Hacker\Python Code\n', 'r') as ka:
    sl(1)
    a = 0
    while True:
        try:
            print(ka.readline(a), end='')
            a+=1
            sl(0.1)
        except ValueError:
            print("error")
            pass