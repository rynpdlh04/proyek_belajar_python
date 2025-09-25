print("====== MENGHITUNG LUAS PERSEGI PANJANG ======")
def hitung_luas_persegi_panjang(panjang, lebar):
    hasil = panjang * lebar
    return hasil

panjang_persegi =int(input("masukkan panjang persegi panjang : "))
lebar_persegi = int(input("masukkan lebar persegi panjang : "))

hasil = hitung_luas_persegi_panjang(panjang_persegi, lebar_persegi)

print("Luas dari persegi panjang persegi tersebut adalah ", hasil)