import pandas as pd

produk = {
    "nama": ["sabun", "shampoo", "pasta gigi"],
    "harga":[5000, 2000, 7000],
    "stok":[40,50,45]
}


df = pd.DataFrame(produk)

df["total_nilai"] = df["harga"] *df["stok"]

print("isi dataframe: \n")
print(df)

print("\nnama produk :\n")
print(df["nama"])

print("\nharga produk :\n")
print(df["harga"])