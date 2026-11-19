# 1. Création et affichage du binôme
binome = ("login1", "login2")
print(f"L'étudiant {binome[0]} est en binome avec l'étudiant {binome[1]}")

# 2. Tentative de modification du second élément
nouveau_login = input("Nouveau login pour le second membre : ")
try:
    binome[1] = nouveau_login
except TypeError as e:
    print("Constatation (modification) :", e)

# 3. Tentative de suppression avec del
try:
    del binome[1]
except TypeError as e:
    print("Constatation (suppression) :", e)

# 4. Formation d'un trinôme
troisieme_login = input("Login du troisième membre : ")
trinome = binome + (troisieme_login,)
print("Trinôme :", trinome)