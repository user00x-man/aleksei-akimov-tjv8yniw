# Ülesanne 9: Summa paarid
#
#   Kirjuta funktsioon `count_pairs`, millel on kaks parameetrit: `numbers` ja
#   `target_sum`. Funktsioon loeb kokku, mitu arvupaari annab kokku
#   `target_sum`. Paari moodustavad kaks arvu eri kohtadelt ja iga paari
#   loetakse üks kord. Kasuta tsüklit tsükli sees. Testid kutsuvad funktsiooni
#   ise välja, aga proovimiseks võid seda ka ise teha. Näiteks
#   `count_pairs([1, 2, 3, 4], 5)` peab andma 2 (1 + 4 ja 2 + 3).
#
#   numbers
#       täisarvud (arvude list)
#   target_sum
#       summa, mida paar peab andma (arv)
#   count_pairs(numbers, target_sum)
#       funktsioon, mille sa kirjutad, tagastab paaride arvu (väljund)
#
# Kontrolli: python test.py 9

def count_pairs(numbers, target_sum):
    pairs = 0 
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] + numbers[j] == target_sum:
                pairs += 1
    return pairs

print(count_pairs([1, 2, 3, 4], 5))