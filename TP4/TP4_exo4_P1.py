L1 = [2, 55, 7, 55, 36, 7, 21, 56, 55, 3, 7, 6,2, 55, 7, 55, 36, 7, 21, 56, 55, 3, 7, 6,2, 55, 7, 55, 36, 7, 21, 56, 55, 3, 7, 6,2, 55, 7, 55, 36, 7, 21, 56, 55, 3, 7, 6,2, 55, 7, 55, 36, 7, 21, 56, 55, 3, 7]

meilleur_elem = L1[0]
max_occ = 0

for i in range(len(L1)):
    courant = L1[i]
    occ = 0
    for j in range(len(L1)):
        if L1[j] == courant:
            occ += 1
    if occ > max_occ:
        max_occ = occ
        meilleur_elem = courant

print(f"Le nombre le plus fréquent dans la liste est le : {meilleur_elem} ({max_occ} x)")