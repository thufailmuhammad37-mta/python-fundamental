print("MATERI 8A - FUNCTION BASIC")
print("==========================")

# function di awali dengan kyword def
def halo_ngab():
    print("halo ngab")
    print("halo juga bang")
halo_ngab()

# function dengan parameter 'nama'
def sapa_sapa(nama):
    print("halo bang ", nama)
    print("apa kabar bang", nama)
    print("----------------")

print("cobain fungsinya:")
halo_ngab()
sapa_sapa("muhammad")
sapa_sapa("thufail")
sapa_sapa("alghifari")

# fungsi luas persegi panjang
def luas_persegi_panjang(panjang, lebar):
    print(">panjang: ", panjang)
    print(">lebar: ", lebar)
    rumus = panjang * lebar
    print("luas pesegi panjang =", rumus)

luas_persegi_panjang(10, 20)  
luas_persegi_panjang(30, 50)  

# latihan function 2d
def luas_alas_tinggi(alas, tinggi):
    print(">alas: ", alas)
    print(">tinggi: ", tinggi)
    rumus = alas * tinggi
    print("luas alas tinggi =", rumus)

luas_alas_tinggi(40, 50)   
luas_alas_tinggi(10, 20) 