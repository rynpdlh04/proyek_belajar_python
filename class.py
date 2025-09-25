class Orang:
    def __init__(self, nama, energi, makan):
        self.nama = nama
        self.energi = energi
        self.makan = makan
    def bermain(self, menit):
        energi = (self.energi - (menit / 3))
        print(f"energi awal {self.nama} adalah {self.energi} setelah bermain, energinya menjadi {energi}")
        
riyan = Orang("riyan", 10, 2)

riyan.bermain(2)