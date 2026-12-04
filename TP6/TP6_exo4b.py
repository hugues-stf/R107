import random

def generer(nbr, vmin, vmax):
    return [random.randint(vmin, vmax) for _ in range(nbr)]

def combienInferieur(table, vseuil):
    compteur = 0
    for val in table:
        if val < vseuil:
            compteur += 1
    return compteur

nb = int(input("Combien de valeurs voulez-vous générer ? "))
vmin = int(input("Valeur minimale (vmin) : "))
vmax = int(input("Valeur maximale (vmax) : "))

rep = input("vous voulez préciser le seuil ? ").strip().lower()
if rep in ("oui", "o"):
    seuil = float(input("Entrez la valeur du seuil : "))
elif rep in ("non", "n"):
    seuil = 30
else:
    seuil = 30

tab = generer(nb, vmin, vmax)
tab.sort()
print(tab)

total = combienInferieur(tab, seuil)
print(f"Il y en a {total} inférieurs à {seuil}")