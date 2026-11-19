tab = [5, 2, 4, 8, 1, 3]
n = len(tab)

for i in range(n - 1):
    indice_min = i
    for j in range(i + 1, n):
        if tab[j] < tab[indice_min]:
            indice_min = j
    if indice_min != i:
        tab[i], tab[indice_min] = tab[indice_min], tab[i]
    print(tab)