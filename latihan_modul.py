import random

print("======= Game Tebak Angka ======")
angka_random = random.randint(1,10)

# Memberikan 5 kesempatan (indeks 4 sampai 0)
for kesempatan in range(4, -1, -1):
    tebakan = int(input("Masukkan angka antara 1 - 10 : "))

    if tebakan == angka_random:
        print("\nSelamat, Anda berhasil menebak angkanya!")
        break  # Menghentikan perulangan karena tebakan benar
    elif tebakan > angka_random:
        print(f"\nAngka yang Anda masukkan terlalu besar. Kesempatan tersisa: {kesempatan}\n")
    else:
        print(f"\nAngka yang Anda masukkan terlalu kecil. Kesempatan tersisa: {kesempatan}\n")

# Ini akan dieksekusi setelah perulangan selesai (baik karena break atau habis kesempatan)
if tebakan != angka_random:
    print(f"Kesempatan Anda habis. Angka yang benar adalah {angka_random}.")


# https://gemini.google.com/app/e7c5816f40fad3ce?hl=id