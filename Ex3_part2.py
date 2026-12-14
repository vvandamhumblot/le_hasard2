import random

nb_parties = 1000
victoires_L = 0
victoires_T = 0

for _ in range(nb_parties):
    L = 0
    T = 0

    while L < 6 and T < 6:
        de = random.randint(1, 6)
        if de == 6:
            L = 6
        else:
            T += 1

    if L == 6:
        victoires_L += 1
    else:
        victoires_T += 1

freq_L = victoires_L / nb_parties
freq_T = victoires_T / nb_parties

print(f"Victoires du lièvre (L) : {victoires_L} (fréquence : {freq_L:.3f})")
print(f"Victoires de la tortue (T) : {victoires_T} (fréquence : {freq_T:.3f})")

if victoires_L > victoires_T:
    print("Le lièvre a gagné le plus de parties.")
elif victoires_T > victoires_L:
    print("La tortue a gagné le plus de parties.")
else:
    print("Les deux animaux ont gagné autant de parties.")