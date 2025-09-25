import json

produk= {
    "nama" : "Shampoo",
    "harga": 2000,
    "stok" : 50,
    "varian" : ["merah", "biru", "hijau"]
}
try:
    with open("produk.json","w") as file:
        json.dump(produk, file, indent=4)

    print(f"Data Produk Berhasil Ditambahkan\n")

    with open("produk.json", "r") as file:
        konten = json.load(file)
        print("isi data : \n")
        print(konten)
except FileNotFoundError:
    print("Error: File tidak ditemukan")