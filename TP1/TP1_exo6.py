minutes_ecoulees = int(input(
    "Saisir le nombre de minutes écoulées depuis le début du mois : "
))

jour = minutes_ecoulees // (24 * 60) + 1
minutes_dans_le_jour = minutes_ecoulees % (24 * 60)
heure = minutes_dans_le_jour // 60
minute = minutes_dans_le_jour % 60

print("Jour du mois :", jour)
print("Heure :", heure)
print("Minute :", minute)