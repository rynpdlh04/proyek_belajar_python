# Import library yang dibutuhkan
import json
import os
import pandas as pd

# Variabel global untuk menyimpan data produk
produk = []

# Fungsi untuk memuat data dari file saat program dimulai
def muat_produk():
    global produk
    if os.path.exists("data_produk.json"):
        try:
            with open("data_produk.json","r") as file:
                json.load(file)
                print(f"Daftar produk berhasil dimuat \n")
        except (json.JSONDecodeError,FileNotFoundError) :
            print("Error : file kosong atau rusak mengembalikan daftar produk kosong. ")
    else:
        print("file data_produk.json tidak ditemukan membuat daftar produk baru.")

# Fungsi untuk menyimpan data ke file
def simpan_produk():
    with open("data_produk.json","w") as file:
        json.dump(produk,file, indent=4)

        print("produk berhasil disimpan!")


# Fungsi untuk menambah produk baru
def tambah_produk():
    global produk
    try: 
        nama = input("Masukkan nama produk : ")
        harga = int(input("Masukkan harga produk : "))
        stok = int(input("Masukkan stok produk : "))
        
        produk_baru ={
            "nama" : nama,
            "harga" : harga,
            "stok" : stok
        }
        produk.append(produk_baru)

        print(f"Produk {nama} berhasil ditambahkan ")
    except ValueError:
        print(f"Masukkan nilai yang valid!.")

    

# Fungsi untuk menampilkan semua produk
def tampilkan_produk():
    if not produk:
        print(f"Tidak ada produk yang tersedia.")
        return
    df = pd.DataFrame(produk)
    df.index = range(1, len(df)+1)
    print(df.to_string())
    print("\n")


# Fungsi untuk menghapus produk
def hapus_produk():
    if not produk:
        print("Tidak ada produk untuk dihapus. \n ")
        return
    
    tampilkan_produk()
    try : 
        index_hapus = int(input("Masukkan nomor index yang ingin dihapus"))

        # memeriksa apakah index valid
        if 1 <= index_hapus <= len(produk):
            nama_produk_dihapus = produk[index_hapus - 1]['nama']
            del produk[index_hapus - 1]
            print(f"produk {nama_produk_dihapus} berhasil dihapus \n")
            simpan_produk()
        else : 
            print("Nomor index tidak valid \n")
    except ValueError:
        print("Input tidak valid. Masukkan nomor yang benar \n")
    

# Loop utama untuk menu interaktif
def menu_utama():
    muat_produk()

    while True:
        print("======= MENU MANAJEMEN PRODUK =======")
        print("1. Tambah produk")
        print("2. Tampilkan produk")
        print("3. Simpan produk")
        print("4. Keluar")
        try : 
            pilihan = int(input("Masukkan pilihan anda (1/2/3/4) : "))
            
            if pilihan == 1:
                tambah_produk()
            elif pilihan == 2:
                tampilkan_produk()
            elif pilihan == 3:
                simpan_produk()
            elif pilihan == 4:
                print("Terimakasi, Sampai bertemu lagi")
                break
            else :
                print("Masukkan pilihan yang valid")
        except ValueError :
            print("pilihan tidak valid, silakan coba lagi")
       
            

# Panggil menu utama untuk menjalankan program
menu_utama()