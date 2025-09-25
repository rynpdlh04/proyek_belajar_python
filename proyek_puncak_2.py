import pandas as pd
import json
import os

# inisialisasi variabel
siswa = []
data_siswa = "data_siswa.json"

# fungsi memuat data siswa
def muat_data():
    global siswa

    if os.path.exists(data_siswa):
        try:
            with open(data_siswa,"r") as file:
                json.load(file)
                print("Data siswa berhasil dimuat.\n")

        except (FileNotFoundError, json.JSONDecodeError):
            print("File json kosong atau rusak. memuat ulang data baru. \n")
        
# fungsi menambah data siswa
def tambah_data():
    global siswa
    try:
        nama = input("Masukkan nama siswa/i : ")
        nik = int(input("Masukkan NIK siswa/i : "))
        usia = int(input("Masukkan usia siswa/i : "))

        data_siswa = {
            "nama" : nama,
            "nik" : nik,
            "usia" : usia
        }

        siswa.append(data_siswa)

    except ValueError:
        print("Masukkan nilai yang valid")

   
# fungsi untuk menyimpan data
def simpan_data():
    global siswa

    with open(data_siswa, "w") as file:
        json.dump(siswa,file,indent=4)
        print("Data siswa berhasil disimpan\n")


# fungsi untuk menampilkan data siswa
def tampilkan_data():
    try: 
        with open(data_siswa, "r") as file:
            data = json.load(file)
            df = pd.json_normalize(data)
            df.index = range(1,len(df)+1)
            print(df)
    except json.JSONDecodeError:
        print("Belum ada data siswa yang dimasukkan")
       

# fungsi untuk menghapus data siswa
def hapus_data():
    global data_siswa

    try: 
        with open(data_siswa, "r") as file:
            data = json.load(file)
            df = pd.json_normalize(data)
            df.index = range(1,len(df)+1)
            print(df)
    except json.JSONDecodeError:
        print("Belum ada data siswa yang dimasukkan")
    try:
        index_hapus =int(input("Masukkan nomor index yang ingin dihapus : "))
        
        if 1 <= index_hapus <=len(df):
            nama_dihapus = df[index_hapus - 1]['nama']
            del df[index_hapus - 1]
            print(f"Data siswa {nama_dihapus} berhasil dihapus")

    except ValueError:
        print("Masukkan nilai index yang valid.")
    except json.JSONDecodeError:
        print("Data siswa kosong")
    except KeyError:
        print("Data gagal dihapus")

def main_menu():
    try:
        while True:
            print("====== Manajemen Data Siswa ======")
            print("1. Tambah data siswa")
            print("2. Simpan data siswa")
            print("3. Tampilkan data siswa")
            print("4. Hapus data siswa")
            print("5. Keluar")
            pilihan = int(input("Masukkan pilihan anda (1/2/3/4) : "))

            if pilihan == 1 :
                tambah_data()
            elif pilihan == 2 :
                simpan_data()
            elif pilihan == 3 :
                tampilkan_data()
            elif pilihan == 4 :
                hapus_data()
            else:
                print("Terimakasih, sampai bertemu kembali")
                return
    except (ValueError, KeyboardInterrupt):
        print("Masukkan nilai yang valid, program selesai")

# eksekusi
main_menu()