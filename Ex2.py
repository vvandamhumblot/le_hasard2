from random import randint

def lance_des():
    return randint(1, 6)

def le_joueur_A_gagne():
    nombre_de_lancers = 0
    six = 0

    while nombre_de_lancers < 5:
        D = lance_des()
        nombre_de_lancers = nombre_de_lancers + 1
        if D == 6:
            six = six + 1
    return six <= 1

def partie5000():
    victoires_A = 0
    for i in range(5000):
        if le_joueur_A_gagne():
            victoires_A += 1
    frequence_A = victoires_A / 5000
    print("Fréquence de victoire du joueur A sur 5000 parties :", frequence_A)

partie5000()