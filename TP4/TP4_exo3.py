nMax = 3
v1 = []
v2 = []

while True:
    n = int(input(f"Quelle est la taille de vos vecteurs [entre 1 et {nMax}] ? "))
    if 1 <= n <= nMax:
        break

print("Saisie du premier vecteur :")
for i in range(n):
    val = float(input(f"v1[{i}]="))
    v1.append(val)

print("Saisie du second vecteur :")
for i in range(n):
    val = float(input(f"v2[{i}]="))
    v2.append(val)

produit_scalaire = 0.0
for i in range(n):
    produit_scalaire += v1[i] * v2[i]

print(f"Le produit scalaire de v1 par v2 vaut {produit_scalaire}")