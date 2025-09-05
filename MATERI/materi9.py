print("MATERI 9 - PYTHON 3 FUNCTION")
print("----------------------------")
def say_hello(name):
# kasih f didepan string untuk penggabungan
    print(F"halo mr. {name}")
    print("-> baik-baik ajaaa")

say_hello_mini = lambda name: print(F"hello mr. {name}")

# panggil fungsinya di bawah ini
say_hello("muhammad")
say_hello("thufail")
print("------------------->")
say_hello_mini("alghifari")
say_hello_mini("tupel")

# contoh penerapan lambda dengan higher-order function
# map() -- sorted -- filter()
print("-------------------->")
jajan_mingguan = [50000, 30000, 70000, 10000, 45000, 15000]

# sorted() -> mengurutkan data
urutkan_uang = sorted(jajan_mingguan)
urutkan_uang_terbalik = sorted(jajan_mingguan, reverse=True)
print(f"urutkan uang: {urutkan_uang}")
print(F"urutkan uang terbalik: {urutkan_uang_terbalik}")

# map() -> mentranformasi data
kurangi_uang = map(lambda uang: uang - 5000, jajan_mingguan)

# list() mengubah data objek map menjadi bentuk list
list_kurangin_uang = list(kurangi_uang)
print(f"map uang berkurang: {list_kurangin_uang}")

# filter() -> menyaring / menfilter data
jajan_banyak = filter(lambda uang: uang > 30000, jajan_mingguan)
list_jajan_banyak = list(jajan_banyak)
print(f"filter jajan diatas 30rb: {list_jajan_banyak}")