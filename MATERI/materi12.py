import json

# tambahkan modlu json
print("MATERI 12 - JSON FILE HANDLING")
print("----------READ JSON-----------")

# 
file_path_json = r"C:\SMAIT HSI IDN\smaithsi.py\LATIHANSMAIT\materi-coba\materi.json"
with open(file_path_json, "r") as file_materi:

# json.load() -> membaca isi file json 
    data_materi = json.load(file_materi)

# akses data json dengan key nya
# keys: title, total, status santri, status lulus, pelajar
print(f"judul berkas: {data_materi['title']}")
print(f"total kelas A: {data_materi['total']}")
print(f"status santri: {data_materi['status_santri']}")
print(f"status kelulusan: {data_materi['status_lulus']}")
print("PELAJARAN:")

# ekstrad data list dengan for loop
for pelajaran in data_materi['pelajaran']:
    print(f">>--> {pelajaran}")

print("-" * 50) # gandakan simbol dngan perkalian
print("| NO | NAMA SURAH | AYAT | TEMPAT TURUN |")   
print("-" * 50)
for surah in data_materi['surah']:
    print(f"| {surah['NO']} | {surah['NAMA']} | {surah['AYAT']} | {surah['TURUN']} |")