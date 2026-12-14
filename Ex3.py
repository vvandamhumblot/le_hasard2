import random


def simuler_partie():
    L = 0
    T = 0

    while L < 6 and T < 6:
        de = random.randint(1, 6)
        if de == 6:
            L = 6
        else:
            T += 1

    if L == 6:
        return "L"
    else:
        return "T"


gagnant = simuler_partie()
if gagnant == "L":
    print("Résultat : Le lièvre (L) a gagné.")
else:
    print("Résultat : La tortue (T) a gagné.")