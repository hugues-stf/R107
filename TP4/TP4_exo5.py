def est_bissextile(annee):
    return (annee % 4 == 0 and annee % 100 != 0) or (annee % 400 == 0)


def verifier_date(chaine):
    if not (len(chaine) == 8 and chaine.isdigit()):
        print("Format invalide : veuillez saisir une date au format jjmmaaaa (8 chiffres).")
        return False

    jour = int(chaine[0:2])
    mois = int(chaine[2:4])
    annee = int(chaine[4:8])

    if annee < 1 or mois < 1 or mois > 12:
        print(f"Date {chaine} incorrecte (mois ou année invalide).")
        return False

    if mois in (1, 3, 5, 7, 8, 10, 12):
        max_jours = 31
    elif mois in (4, 6, 9, 11):
        max_jours = 30
    else:  # mois == 2
        max_jours = 29 if est_bissextile(annee) else 28

    if 1 <= jour <= max_jours:
        print(f"Date {chaine} correcte.")
        return True
    else:
        print(f"Date {chaine} incorrecte (jour invalide pour ce mois/cette année).")
        return False


tests = ["12071923", "31041999", "29022022", "28022002", "31062023", "32052024", "00052022"]
for d in tests:
    verifier_date(d)