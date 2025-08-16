from time import sleep as sl
def fire(ammo):
    for x in range(ammo+1):
        print(f'{x}/{ammo}')
        sl(x/2)
    print("Reload....")

fire(10)

























