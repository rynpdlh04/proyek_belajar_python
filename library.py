import datetime
import os

waktu_sekarang = datetime.datetime.now()
nama = input("Masukkan nama anda : ")
nama_file = "data_pengguna.txt"

if os.path.exists("data_pengguna.txt"):
    with open("data_pengguna.txt") as file:
        konten = file.read()
        print(konten)
else:
    pesan = f"pengguna {nama} baru bergabung pada {waktu_sekarang.strftime('%Y-%m-%d %H:%M:%S')}"
    with open("data_pengguna.txt","w") as file:
        file.write(pesan)
        print("Selamat datang!, Catatan anda berhasil disimpan")