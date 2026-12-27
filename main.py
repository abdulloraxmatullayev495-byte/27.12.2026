def kuch_hisobla(massa, tezlanish):
    kuch = massa * tezlanish
    return kuch

massa = float(input("Massani kiriting (kg): "))
tezlanish = float(input("Tezlanishni kiriting (m/s²): "))

natija = kuch_hisobla(massa, tezlanish)

print("Jismga ta'sir qiluvchi kuch:", natija, "N")