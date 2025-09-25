import pandas as pd
import json

kontak = {
    "nama": [],
    "nomor": []
}
def tambah_kontak():
    nama = input("Masukkan nama kontak : ")
    nomor = input("Masukkan nomor kontak : ")
    kontak["nama"].append(nama)
    kontak["nomor"].append(nomor)

    print(f"Kontak {nama} berhasil ditambahkan!\n")

def tampilkan_kontak():
    df = pd.DataFrame(kontak)
    print(f"\n{df}\n")

def simpan_kontak():
    with open("daftar_kontak.txt", "w") as file:
        json.dump(kontak, file, indent=4)
        
    print("Kontak berhasil disimpan\n")

def muat_kontak():
    try: 
        with open("daftar_kontak.txt","r") as file:
            konten = json.load(file)
            print("Daftar Kontak : \n")
            print(konten)
            return konten
    
    except FileNotFoundError:
        print("Error : File tidak ditemukan")

    print("DAFTAR KONTAK : \n")
    try:
        kontak = muat_kontak()
    except FileNotFoundError:
        print("file tidak ditemukan \n")
        kontak = {"nama" :[], "nomor" : []}

    print("======= PILIH MENU ======\n")
    print("1.Tambah Kontak \n"
        "2.Tampilkan Kontak\n" \
        "3.Keluar \n")

while True:
    try:
        pilihan = int(input("Masukkan pilihan anda (1/2/3) : "))
        if pilihan == 1:
            tambah_kontak()

            simpan = input("simpan kontak? (y/n) :")
            if simpan.lower() == 'y':
                simpan_kontak()
        elif pilihan == 2:
                tampilkan_kontak()
        elif pilihan == 3:
            print("Terimakasih, sampai bertemu lagi\n")
            break
        else:
            print("Masukkan pilihan yang valid!\n")
    except ValueError:
        print("Masukkan pilihan yang valid!")

        





