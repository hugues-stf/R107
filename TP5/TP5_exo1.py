nom1 = input("Entrez le nom de la 1re personne : ")
prenom1 = input("Entrez le prénom de la 1re personne : ")

nom2 = input("Entrez le nom de la 2e personne : ")
prenom2 = input("Entrez le prénom de la 2e personne : ")

p1 = (nom1.upper(), prenom1.capitalize())
p2 = (nom2.upper(), prenom2.capitalize())

if p2 < p1:
    p1, p2 = p2, p1

print(f"{p1[1]} {p1[0]}")
print(f"{p2[1]} {p2[0]}") 