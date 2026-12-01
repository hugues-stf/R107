nom_equipement = "SW_01"
debit = 987.654321
nb_paquets = 123456789
taux_perte = 0.03456

print("equipement : %s" % nom_equipement)
print("debit : %s.2f Mbits" % debit)
print("Nombre de Paquets ; %d" %nb_paquets)

print("\nEquipement : {}". format(nom_equipement))
print("Débit : {:.2f} Mbits".format(debit))
print("Nombre de Paquets :{}".format(nb_paquets))

print(f"\nEquipement : {nom_equipement}")
print(f"Débit : {debit:.2f} Mbits")
print(f"taux de perte : {taux_perte:.2%}")
print(f"Nombre de paquet : {nb_paquets}")
print(f"Nombre de paquet : {nb_paquets:,}")
print(f"Nombre de paquet : {nb_paquets:_}")
print(f"Nombre de paquet : *{nb_paquets:>12}*")
print(f"Nombre de paquet : *{nb_paquets:^12}*")
print(f"Nombre de paquet : *{nb_paquets:<12}*")