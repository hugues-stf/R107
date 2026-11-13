tab = [1, "Eh!", 3, "Oh!"]
print(type(tab))  # Affiche le type de la variable (list)

# Boucle for pour parcourir les éléments directement
for val in tab:
    print(val)

tab[3] = "Ah!"  # Modification du 4ème élément ("Oh!" devient "Ah!")

# Boucle for avec les indices (parcours via la longueur de la liste)
for i in range(len(tab)):
    print(tab[i])


# Boucle while équivalente
i = 0
while i < len(tab):
    print(tab[i])
    i += 1