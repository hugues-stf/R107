T = input("Saisissez une chaîne de caractères : ")

# 1. Taille de la chaîne sans len()
taille = 0
for _ in T:
    taille += 1

# 2. Pourcentage de voyelles
voyelles = "aeiouyAEIOUY"
nb_voyelles = 0
for c in T:
    if c in voyelles:
        nb_voyelles += 1

pourcentage_voyelles = (nb_voyelles / taille * 100) if taille > 0 else 0.0

# 3 & 4. Recherche de la sous-chaîne "wagon" sans find() ni count()
motif = "wagon"
taille_motif = 5  # longueur connue de "wagon"
t_minus = T.lower()

positions = []
if taille >= taille_motif:
    for i in range(taille - taille_motif + 1):
        match = True
        for j in range(taille_motif):
            if t_minus[i + j] != motif[j]:
                match = False
                break
        if match:
            positions.append(i)

print(f"1. Taille de la chaîne : {taille}")
print(f"2. Pourcentage de voyelles : {pourcentage_voyelles:.2f}%")

if len(positions) > 0:
    print(f"3. 'wagon' est présent : première occurrence à l'indice {positions[0]}")
else:
    print("3. 'wagon' n'est pas une sous-chaîne.")

print(f"4. Nombre d'occurrences de 'wagon' : {len(positions)}")