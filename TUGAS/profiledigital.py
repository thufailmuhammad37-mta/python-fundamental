# Program Data Diri Gaya Digital

# 1. Info dasar
nama = input(" Nama lengkap: ")
umur = input(" Umur: ")
kelas = input(" Kelas: ")
cita2 = input(" Cita-cita atau profesi impian: ")
hobi = input(" Hobi favorit: ")
belajar = input(" Lebih suka belajar pagi atau malam?: ")

# 2. Pilih gaya digital
print("\nPILIH GAYA DIGITAL KAMU (ketik angkanya aja):")
print("1. Wibu (Anak anime banget)")
print("2. Gamer (Ranked jalan terus)")
print("3. K-Popers (Ngikutin gaya Korea)")
print("4. Anak konten (Tiktoker/Youtuber wannabe)")
print("5. Anak nongki (Yang penting ngumpul)")

gaya = input("Pilihan kamu (1-5): ")

# 3. Pertanyaan tambahan
if gaya == "1":
    tambahan = input("Siapa waifu atau husbando kamu?: ")
elif gaya == "2":
    tambahan = input("Game favorit kamu apa?: ")
elif gaya == "3":
    tambahan = input("Siapa bias kamu?: ")
elif gaya == "4":
    tambahan = input("Platform favorit kamu? TikTok? YouTube?: ")
elif gaya == "5":
    tambahan = input("Nongkrong paling sering di mana?: ")
else:
    tambahan = "Gaya nggak jelas, tapi tetep keren "

# 4. Pertanyaan bonus
bonus = input("\nPertanyaan bonus \nAPAKAH TEMAN DI SEBELAHMU BAU? (YA/TIDAK): ")

# Jawaban lucu
if bonus == "ya":
    print(" Waduh! Bagiin parfum dong!")
else:
    print(" Syukurlah, hidung aman hari ini.")





