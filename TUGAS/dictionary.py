thufail = {
    "umur" : 17,
    "asal" : "jakarta",
    "kelas" : "10.A",
}    
# 1. mengakses nilainya
print(thufail["umur"])
print(thufail["asal"])
print(thufail["kelas"])

# 2. menambahkan nilai
thufail["berat_badan"] = 43
print(thufail)

# 3. mengubah nilai
thufail["berat_badan"] = 41
print(thufail)

# 4. menghapus nilai
del(thufail["berat_badan"])
print(thufail)

# 5. mencetak key
print("umur" in thufail)

# 6.mendapatkan semua key dan valeunya
print(thufail.keys())
# cara ngecek ada value apa aja
print(thufail.values())

# 7. looping
for key in thufail:
    print(key)

for value in thufail.values():
    print(value)

for key, value in thufail.items():
    print(f"{key} -> {value}")        

kelas = {
    "nama": "thufail",
    "umur": 17,
    "asal": "jakarta",
    "hobi": ""
}
    