print("materi 6 - python data structure")
print("--------------------------------")
# list [] (berurutan, bisa di ubah, boleh duplikat)
daftar_belanja = [
    "teh desa",
    "naspad kawan lamo",
    "pisang kembung",
]
print("isi tas belanja:", daftar_belanja)  
print("item ke-1:", daftar_belanja[0])
print("item ke-2:", daftar_belanja[1]) 
# append() menambah item baru ke list
daftar_belanja.append("olive chiken") 
daftar_belanja.append("gabin")
print("isi tas belanja skrg:, daftar_belanja")
print("item ke-4:", daftar_belanja[3])
# remove() menghapus item dari list
daftar_belanja.remove("pisang kembung")
print("isi tas belanja akhir:", daftar_belanja)

print("----- TUPLE -----")
# tuple (berurut, tidak bisa diubah, boleh duplikat)
# penuliasannya menggunakan ()
ttl = ("jakarta", 30, "maret", 2008)
print("tempat_lahir, tgl_lahir thufail:", ttl)
# [no_index] akses data tuple
print("tempat:", ttl[0])
print("tanggal:", ttl[1])
print("bulan:", ttl[2])
print("tahun:", ttl[3])
# unpacking tuple ke variable baru
tempat_lahir, tgl_lahir, bulan_lahir, thn_lahir = ttl
print(tempat_lahir)

# manipulasi list lanjutan
jajan_thufail = [5000, "pentol", "cireng"]
jajan_tegar = ["bakso", "nasgor"]
jajan_thufail_dan_tegar = jajan_thufail + jajan_tegar
print(jajan_thufail_dan_tegar)
# list multi-dimensi
list_minuman = [
    ["kopi", "susu", "teh"],
    ["jus apel", "jus melon", "jus jeruk"],
    ["es teler", "es campur", "es dawet"],
]
print(list_minuman)    
# tiap baris punya 3 index (0, 1, 2)
print(list_minuman[2][1]) # akses es campur


