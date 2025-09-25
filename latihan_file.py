pesan = input("Masukkan pesan anda disini : ")
try:
    with open("text_rahasia.txt", "w") as file:
        file.write(pesan)

    print(f"file text_rahasia.txt telah dibuat\n")

    with open("text_rahasia.txt", "r") as file:
        konten = file.read()
        print(f"isi file : \n")
        print(konten)
    
except FileNotFoundError:
    print("Error = file tidak ditemukan")