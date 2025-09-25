import pandas as pd

nama = input("masukkan nama : ")
kontak = input("masukkan nomor : ")

daftar = {
    'nama' : nama,
    'kontak' : kontak
}

df = pd.DataFrame(daftar)

print(df)