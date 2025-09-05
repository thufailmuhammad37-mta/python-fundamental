print("MATERI 7 - PYTHON DATA STURCTURE ")
print("---------------------------------")

# set -> { } -> tidak berurutan, berubah, tidak duplikat 
game_azka = {"valorant", "delta", "roblox", "ml", "point blank"}
game_zaky = {"minecraft", "roblox", "zombie plants", "cod", "sportify"}
game_azka.add('minecraft')
game_azka.add('point blank')
game_azka.add('ml')
game_zaky.add('roblox')
game_zaky.add('sportify')
game_zaky.add('cod')
game_azka.remove('valorant')

print("game azka: ", game_azka)
print("game zaky: ", game_zaky)
game_gabungan = game_azka | game_zaky
print("daftar game: ", game_gabungan)

# for (loop) untuk mengeluarkan isi item dari set
for game in game_gabungan:
    print(game)
    print('---> tranfers data', game, 'ps5' )

# dictionary (dict) -> {key:value} / {kunci:isi}
print("---------dict---------")

kamus_anime = {
    "one_piece": "monkey d luffy",
    "blue_lock": "isagi ren",
    "demon_slayer": "tanjiro",
"waifu": {
    "one_piece": "big mom",
    "demon_slayer": "nezuko",
  }
}

print("kamus anime:", kamus_anime)
print("MC demon slayer:", kamus_anime["demon_slayer"])
print("waifu one piece:", kamus_anime["waifu"]["one_piece"])

# nambah item baru ke dictionary
kamus_anime['naruto'] = "shikamaru"
print("MC naruto:", kamus_anime["naruto"])

#mengubah item dari dictionary
kamus_anime['demon_slayer'] = 'zenitsu'

# menghapus item dari dictionary
del(kamus_anime["blue_lock"])
print("kamus anime terbaru:", kamus_anime)











# dictionary (dict) -> {key:value}