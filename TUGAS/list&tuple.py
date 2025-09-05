buah = ["kelapa", "semangka", "pisang", "durian"]
print(buah[1])

# operasi dasar pada list
# 1. mengakses elemen [index]
buah[2] = "jambu"
print(buah)

# 2. mengubah nilainya
# 3. menambah elemen
# di akhir
buah.append("anggur")
print(buah)

# di index terserah
buah.insert(4, 'cherry')
print(buah)

# 4. menghapus elemen
# menghapus berdasarkan isi
buah.remove('cherry')
print(buah)

# menghapus berdasarkan index
buah.pop(0)
print(buah)

# 5. panjang list
print(len(buah))

# 6. mencetak seluruh isi list menggunakan looping
for item in buah:
    print(item)

print ("===== MASUKAN NAMA BUAH KAMU =====")

daftar_buah = []
for i in range(5):
    buah = input(f"masukan nama buah ke{i+1}: ")
    daftar_buah.append(buah)
print("/ndaftar buah anda:")    
for i in range(len(daftar_buah)):
    print(f"{i+1}. {daftar_buah[i]}")