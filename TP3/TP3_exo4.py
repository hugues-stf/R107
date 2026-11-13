n = int(input("Entrez un entier n : "))
choix = input("Choisissez la boucle ('for' ou 'while') : ")

factorielle = 1

if choix == "for":
    for i in range(1, n + 1):
        factorielle *= i
        print(f"Étape {i} : factorielle = {factorielle}")

elif choix == "while":
    i = 1
    while i <= n:
        factorielle *= i
        print(f"Étape {i} : factorielle = {factorielle}")
        i += 1
else:
    print("Choix invalide.")