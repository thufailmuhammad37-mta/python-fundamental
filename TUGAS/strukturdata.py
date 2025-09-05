jadwal_piket_asrama = ["muhammad : senin", "thufail : selasa", "alghifari : rabu"]
print("-> JADWAL PIKET ASRAMA:")
for item in jadwal_piket_asrama:
    print(f"- {item}")

print("--------------------------------->")
rukun_islam = ('syahadat', 'shalat', 'zakat', 'puasa', 'haji')
print("-> DAFTAR RUKUN ISLAM:")
for i in range(len(rukun_islam)):
    print(f"{i+1}. {rukun_islam[i]}")

print("--------------------------------->")
kitab_pelajaran = {'kitab tahajji', 'kitab fiqih', 'kitab nahwu'}
print("-> DAFTAR KITAB PELAJARAN:")
for item in kitab_pelajaran:
    print(f"- {item}")

print("--------------------------------->")
biodata = {
    'nama:' : 'thufail',
    'kelas:' : 'X-A',
    'hafalan_juz:' : '5'
    }
print("-> BIODATA SANTRI:")
for keys, value in biodata.items():
    print(f"{keys}: {value}")
