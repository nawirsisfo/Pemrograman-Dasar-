print("\nARRAY") 

mahasiswa = ["Rofi", "Tilla", "Nawir", "Fuad"]
print("Daftar mahasiswa awal:", mahasiswa)

print("Mahasiswa pertama:", mahasiswa[0])

# Menambahkan elemen baru 
mahasiswa.append("Aulia")
print("Daftar mahasiswa setelah ditambah:", mahasiswa)

# Menghapus satu elemen 
mahasiswa.remove("Nawir")
print("Daftar mahasiswa setelah dihilangkan satu:", mahasiswa)

print("\nDICTIONARY") 

pakaian_info = {
    "kaos": {"harga": 50000, "stok": 20},
    "kemeja": {"harga": 120000, "stok": 15},
    "celana": {"harga": 90000, "stok": 25},
    "jaket": {"harga": 150000, "stok": 10}
}

harga_dict = {
    'kaos': 50000,
    'kemeja': 120000,
    'celana': 90000,
    'jaket': 150000
}

stok_dict = {
    'kaos': 20,
    'kemeja': 15,
    'celana': 25,
    'jaket': 10
}

print("Daftar Harga:")
for nama, harga in harga_dict.items():
    print(f"{nama}: {harga}")

print("\nDaftar Stok:")
for nama, stok in stok_dict.items():
    print(f"{nama}: {stok}")

print("\nDaftar pakaian di toko:")
for pakaian, info in pakaian_info.items():
    print(f"{pakaian}: Harga: Rp{info['harga']}, Stok {info['stok']}")