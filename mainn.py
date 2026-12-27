def tezlik_hisobla(masofa, vaqt):
    tezlik = masofa / vaqt
    return tezlik


masofa = float(input("Masofani kiriting (metr): "))
vaqt = float(input("Vaqtni kiriting (sekund): "))

natija = tezlik_hisobla(masofa, vaqt)

print("Tezlik:", natija, "m/s")