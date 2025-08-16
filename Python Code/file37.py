import time
file = r'C:\Users\ASUS\Desktop\Hacker\Python Subject\Projek Uji Coba 4'
try:
    file_open = open('file.txt', 'w')
    file_open.write('example file')
finally:
    file_open.close
time.sleep(1)
with open('file.txt', 'r') as filee:
    content = filee.read()
    print(content)

