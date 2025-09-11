import requests

url_arab = "https://api.alquran.cloud/v1/ayah/2:255/quran-simple"
url_inggris = "https://api.alquran.cloud/v1/ayah/2:255/en.asad"

respon_arab = requests.get(url_arab)
respon_inggris = requests.get(url_inggris)

data_arab = respon_arab.json()
data_inggris = respon_inggris.json()

ayat_arab = data_arab["data"]["text"]
ayat_inggris = data_inggris["data"]["text"]

print("Ayat Al-Kursi (2:255) - Arab:")
print(ayat_arab)
print("\nTerjemah (EN, Asad):")
print(ayat_inggris)