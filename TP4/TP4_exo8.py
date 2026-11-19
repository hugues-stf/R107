# 1. Dictionnaire personnel et affichage
moi = {
    "firstname": "hugues",
    "name": "stefan-schorlé",
    "promo": 2026,
    "group": "RT13",
}
print(
    f"votre nom est '{moi['name']}', prénom est '{moi['firstname']}', "
    f"vous faites partie de la promo '{moi['promo']}' et votre groupe est '{moi['group']}'"
)

# 2. Affichage via keys(), values(), items()
dic = {"name": "toto", "firstname": "titi", "promo": 2026, "group": 202}

print("Les clés du dictionnaire sont :")
for k in dic.keys():
    print(k)

print("Les valeurs du dictionnaire sont :")
for v in dic.values():
    print(v)

print("Les tuplets du dictionnaire sont :")
for k, v in dic.items():
    print(f"({k}, {v})")

# 3. Second dictionnaire pour former un binôme
autre = {"name": "tutu", "firstname": "tata", "promo": 2026, "group": 102}

# 4. Dictionnaire "binome" indexé par identifiant / numéro de poste
binome = {
    "poste_01": dic,
    "poste_02": autre,
}

# 5. Affichage ligne par ligne des membres du binôme
print("Les étudiants formants le binôme sont :")
for membre in binome.values():
    print(f"L'étudiant {membre['name']} {membre['firstname']} du groupe {membre['group']}")