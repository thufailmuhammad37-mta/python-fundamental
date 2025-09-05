import TUGAS.CSV.doa as doa
import TUGAS.CSV.list_uang as list_uang
import TUGAS.CSV.ranking as ranking
import TUGAS.CSV.emoji as emoji
import csv

doa_tidur = doa.doa_tidur()
print(f"doa tidur: {doa_tidur}")

doa_bangun_tidur = doa.doa_bangun_tidur()
print(f"doa bangun tidur: {doa_bangun_tidur}")

doa_makan = doa.doa_makan()
print(f"doa makan: {doa_makan}")

doa_sesudah_makan = doa.doa_sesudah_makan()
print(f"doa sesudah makan: {doa_sesudah_makan}")

uang_jajan = [50000, 30000, 15000, 70000, 100000]
print(list_uang.tambah_lima_rebu(uang_jajan))

nilai_list = [75, 90, 60, 88, 100, 55 ]
print(ranking.urutkan_nilai(nilai_list))

mood = ["senang", "biasa", "sedih", "semangat"]
print(emoji.convert_mood(mood))

file_path = r"C:\SMAIT HSI IDN\smaithsi.py\LATIHANSMAIT\data.csv"

with open(file_path, "r") as file_baru:
    read = csv.reader(file_baru)
    list_read = list(read)

    print("SEMUA DATA")
    print("-" * 20)
    for baris in list_read:
        no = baris[0]
        nama = baris[1]
        kelas = baris[2]

        print(f"{no} | {nama} | {kelas}")

# TAMBAH DATA
with open(file_path, "a", newline="") as file_baru:
    write = csv.writer(file_baru)
    write.writerow(["4", "thufail", "A"])