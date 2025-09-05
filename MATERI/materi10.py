import csv

print("MATERI 10 - FILE HANDLING")
print("-------------------------")

# buka file
file_path = r"C:\Users\muhammad thufail\OneDrive\Dokumen\smaithsi.py\LATIHANSMAIT\materi-coba\pesan.txt"
file_pesan = open(file_path, "r")

# baca isi file
isi_pesan = file_pesan.read()

# tampilkan output isi pesan
print(f"ISI PESAN => {isi_pesan}")

# tutup file
file_pesan.close

print('------OPEN CSV FILE------')
file_path_csv = r"C:\Users\muhammad thufail\OneDrive\Dokumen\smaithsi.py\LATIHANSMAIT\materi-coba\jajan.csv"
file_jajan = open(file_path_csv, "r")

# read() -> membaca isi file
isi_table_jajan = file_jajan.read()
print(f"TABLE JAJAN => {isi_table_jajan}") 

# tutup file
file_jajan.close()

print('------APPEND CSV FILE------')
jajan_baru = [6,"syahid",100000]
print(f"jajan baru: {jajan_baru}")

# open() -> membuka file dari file path
# mode 'a' -> append (tambah data)
# newline -> tambah baris baru dengan teks kosong
# with ... as -> buka file dengan tutup otomatis
with open(file_path_csv, "a", newline="") as file_jajan:

# aktifkan mode writer csv dari file target
    writer = csv.writer(file_jajan)

# tambahkan baris dari variable jajan baru
    writer.writerow(jajan_baru)




