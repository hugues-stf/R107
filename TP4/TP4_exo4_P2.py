L1 = [2, 7, 5, 6, 7, 1, 6, 2, 1, 7, 6]

meilleur_elem = L1[0]
max_occ = L1.count(meilleur_elem)

for elem in L1:
    occ = L1.count(elem)
    if occ > max_occ:
        max_occ = occ
        meilleur_elem = elem

print(f"Le nombre le plus fréquent dans la liste est le : {meilleur_elem} ({max_occ} x)")