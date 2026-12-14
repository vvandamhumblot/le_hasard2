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

    if six <= 1:
        print("le joueur A à gagné")
    else:
        print("la banque a gagné")

le_joueur_A_gagne()