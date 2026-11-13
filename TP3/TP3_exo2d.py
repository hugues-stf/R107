X = int(input("Donnez un nombre X (> 1) : "))
somme = 0
N = 0

while somme + (N + 1) <= X:
    N += 1
    somme += N

print(f"Le nombre N recherché est {N} (somme = {somme})")