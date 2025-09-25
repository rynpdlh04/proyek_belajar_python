print(" ======= KALKULATOR SEDERHANA ====== ")
print("" \
"1. Penjumlahan \n"
"2. Pengurangan \n"
"3. Perkalian \n"
"4. Pembagian \n")

do:
    try:
        pilihan = int(input("Masukkan pilihan anda : "))
        angka1 = int(input("Masukkan angka pertama : "))
        angka2 = int(input("Masukkan angka kedua : "))

        if pilihan == 1:
            hasil = angka1 + angka2
            print(f"hasil penjumlahan dari {angka1} dan {angka2} adalah {hasil}")
        elif pilihan == 2:
            hasil = angka1 - angka2
            print(f"hasil pengurangan dari {angka1} dan {angka2} adalah {hasil}")
        elif pilihan == 3:
            hasil = angka1 * angka2
            print(f"hasil perkalian dari {angka1} dan {angka2} adalah {hasil}")
        elif pilihan == 4:
            hasil = angka1 / angka2
            print(f"hasil penjumlahan dari {angka1} dan {angka2} adalah {hasil}")
        else:
             print("Masukkan pilihan yang valid!")
        
        ulang = input("Apakah anda ingin berhitung lagi? (y/n)")
    except ValueError:
            print(f"Masukkan angka yang valid")
    except ZeroDivisionError:
            print(f"Angka tidak bisa dibagi dengan 0")



while:
    ulang == "y"