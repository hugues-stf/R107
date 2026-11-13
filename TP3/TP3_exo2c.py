inf_10 = 0
entre_10_15 = 0
sup_15 = 0

for i in range(10):
    valeur = float(input(f"Entrez la valeur {i+1} (entre 0 et 20) : "))
    while valeur < 0 or valeur > 20:
        valeur = float(
            input("Erreur. Entrez une valeur comprise entre 0 et 20 : ")
        )

    if valeur < 10:
        inf_10 += 1
    elif valeur < 15:
        entre_10_15 += 1
    else:
        sup_15 += 1

print(f"Nombre de valeurs < 10 : {inf_10}")
print(f"Nombre de valeurs >= 10 et < 15 : {entre_10_15}")
print(f"Nombre de valeurs >= 15 : {sup_15}")