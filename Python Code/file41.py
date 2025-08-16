import time
class HP():
    def __init__(self, brand, RAM: int, Storage: int, Processor: int):
        self.brand = brand
        self.RAM = RAM
        self.kondisi_HP = False
        self.volume : int = 5
        self.Storage = Storage
        self.Processor = Processor

    def nyala(self):
        print(self.volume)
        if self.kondisi_HP == False:
            self.kondisi_HP = True
            print("kini HP mu telah menyala")
        else:
            print("HP sudah menyala dari tadi")

    def mati(self):
        if self.kondisi_HP == True:
            self.kondisi_HP = False
            print("kini HP mu telah mati")
        else:
            print("HP sudah mati dari tadi")

    def volume_naik(self):
        if self.volume < 10:
            self.volume +=1
            print(f'Volume mu kini : {self.volume}')
        elif self.volume == 10:
            print("volume mu mencapai maksimal")

    def volume_turun(self):
        if self.volume > 0:
            self.volume -=1            
            print(f'Volume mu kini : {self.volume}')
        elif self.volume == 0:
            print("volume mu mencapai minimal")

    def __str__(self):
        y = f"""
        HP {self.brand} memiliki Processor = {self.Processor}
        HP {self.brand} memiliki RAM = {self.RAM}
        HP {self.brand} memiliki Storage = {self.Storage}
"""
        return y
    def __repr__(self):
        y = f"""{self.brand} RAM = {self.RAM}, Processor = {self.Processor}, Storage = {self.Storage}"""

MyOPPO = HP("OPPO", 16, 512, "Snapdragon")
MySamsung = HP("Samsung", 8, 1024, "Intel COre I7")
MyVivo = HP("Vivo", 16, 256, "AmdRyzen3")

print(repr.MyOPPO)

