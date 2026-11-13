# Exercice 1: Table de multiplication
nombre = float(
    input("Vous cherchez la table de multiplication de quel nombre ? ")
)
table = []

for i in range(10):
    resultat = round(nombre * i, 2)  # Utilisation de round() pour éviter les erreurs d'arrondi des floats
    table.append(resultat)
    print(f"{nombre} * {i} = {resultat}")