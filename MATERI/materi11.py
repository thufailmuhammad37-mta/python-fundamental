import csv

print("MATERI 11 - FILE HANDLING PART 2")
print("-------- UPDATE CSV --------")

# baca semua file -> esktrak data -> buat data baru
# -> tulis ulang semua isi barisnya dengan modde 'w'
file_path_csv = r"C:\Users\muhammad thufail\OneDrive\Dokumen\smaithsi.py\materi-coba\jajan.csv"

# siapkan data jajan kosong untuk menampung data dari csv ke list
data_jajan = []

# 1. baca seluruh data
with open(file_path_csv, "r") as file_jajan:

    # csv.reader() -> membaca isi file csv
    isi_table_jajan = csv.reader(file_jajan)

    # esktrak semua data dengan for loop
    for item_jajan in isi_table_jajan:
         print(item_jajan)

         # tambah item ke list data jajan
         data_jajan.append(item_jajan)

# print(f"list data jajan => {data_jajan}")    

# 2. mengubah atau membuat data baru
for item in data_jajan:
    print(f"proses item no => {item[0]}")  
    print(item)
    # jika kolom nama adalah (index 1) adalah "nama"
    if item[2] == "thufail":
        uang_jajan_baru = 15000

        # ganti kolom uang (index 2) dengan nilai baru
        item[2] = 15000
        print(f"data ditemukan, ganti uang jajan {uang_jajan_baru}")
print(">>------------------------->>>")

# hapus data di list by index 2
del data_jajan[2]

print(f"DATA JAJAN TERKINI: {data_jajan}")

# 4. TULIS ULANG data dengan mode 'w' -> write
with open(file_path_csv, "w", newline="") as file_jajan:
    writer = csv.writer(file_jajan)

    # .writerows() -> tulis sekali banyak 
    writer.writerows(data_jajan)


