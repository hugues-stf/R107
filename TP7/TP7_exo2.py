chaine_etudiants = """213615200; BESNIER; JEAN
213565488; DUPOND; MARC
214665555; DURAND; JULIE"""


def parser_etudiants(chaine: str) -> dict[str, str]:
    """Convertit une chaîne multi-lignes 'num; nom; prenom' en dictionnaire."""
    etudiants: dict[str, str] = {}

    for ligne in chaine.strip().splitlines():
        if not ligne.strip():
            continue
        parties = [champ.strip() for champ in ligne.split(";")]
        if len(parties) == 3:
            num_etudiant, nom, prenom = parties
            etudiants[num_etudiant] = f"{prenom} {nom}"

    return etudiants


print(parser_etudiants(chaine_etudiants))