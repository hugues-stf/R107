import random

secret = random.randint(0, 100)
essai = -1
compteur = 0

print("Jeu du nombre mystère (entre 0 et 100) !")

while essai != secret:
    essai = int(input("Votre proposition : "))
    compteur += 1

    if essai < secret:
        print("C'est plus grand !")
    elif essai > secret:
        print("C'est plus petit !")
    else:
        print(
            f"Bravo ! Vous avez trouvé en {compteur} tour(s)."
        )