# Ülesanne 2: Bussipilet
#
#   Bussipileti hind oleneb vanusest. Alla 7-aastased sõidavad tasuta (0 eurot).
#   Kuni 19-aastased ja 63-aastased või vanemad maksavad 1 euro. Kõik teised
#   maksavad 2 eurot. Kui vanus on alla 0 või üle 120, on see valesti sisestatud
#   ja hind on -1. Küsi kasutajalt vanus ja prindi hind. Viimane arv, mille
#   programm prindib, peab olema hind, ka siis, kui see on -1. Kui prindid
#   veateate, prindi see enne hinda.
#
#   sisend 1  sõitja vanus aastates (täisarv)
#   väljund   prindi pileti hind eurodes
#
# Kontrolli: python test.py 2

vanus = int(input("Sisesta vanus: "))

if vanus < 0 or vanus > 120:
    print("Vigane vanus")
    hind = -1
elif vanus < 7:
    hind = 0
elif vanus <= 19 or vanus >=63:
    hind = 1
else:
    hind = 2 

print(hind)