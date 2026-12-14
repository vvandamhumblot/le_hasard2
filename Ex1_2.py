from random import randint

nombre_de_lancers = 0
six = 0 
D = 0

def lance_des():
    D = randint(1, 6)
    return D

def le_joueur_A_gagne():
    while D <= 6 and nombre_de_lancers <= 4 :
        D = lance_des()
        nombre_de_lancer = nombre_de_lancers + 1
    if D <= 6:
        six = six + 1
    if six <= 1:
        print("le joueur A à gagné")
    else:
        print("la banque a gagné")