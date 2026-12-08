from datetime import datetime

TARIFS_BASE: dict[tuple[str, str], str] = {
    ("jeune_novice", "0"): "Rouge",
    ("jeune_novice", "1"): "Refus",
    ("jeune_novice", "2"): "Refus",
    ("jeune_novice", "plus_2"): "Refus",
    ("intermediaire", "0"): "Orange",
    ("intermediaire", "1"): "Rouge",
    ("intermediaire", "2"): "Refus",
    ("intermediaire", "plus_2"): "Refus",
    ("experimente", "0"): "Vert",
    ("experimente", "1"): "Orange",
    ("experimente", "2"): "Rouge",
    ("experimente", "plus_2"): "Refus",
}

AMELIORATIONS_FIDELITE: dict[str, str] = {
    "Rouge": "Orange",
    "Orange": "Vert",
    "Vert": "Bleu",
}


def _categorie_accidents(nb_accidents: int) -> str:
    if nb_accidents == 0:
        return "0"
    if nb_accidents == 1:
        return "1"
    if nb_accidents == 2:
        return "2"
    return "plus_2"


def assurance(
    age: int,
    annee_permis: int,
    nb_accidents: int,
    anciennete: int,
    annee_courante: int | None = None,
) -> str:
    """Calcule le tarif d'assurance avec gestion des anomalies et fidélité."""
    if annee_courante is None:
        annee_courante = datetime.now().year

    # Gestion des anomalies
    if (
        nb_accidents < 0
        or anciennete < 0
        or age < 16
        or annee_permis > annee_courante
        or (annee_courante - anciennete) < annee_permis
    ):
        return "Anomalie"

    anciennete_permis = annee_courante - annee_permis
    moins_25 = age < 25
    permis_moins_2_ans = anciennete_permis < 2

    if moins_25 and permis_moins_2_ans:
        profil = "jeune_novice"
    elif (not moins_25) and (not permis_moins_2_ans):
        profil = "experimente"
    else:
        profil = "intermediaire"

    tarif = TARIFS_BASE[(profil, _categorie_accidents(nb_accidents))]

    if anciennete > 1 and tarif in AMELIORATIONS_FIDELITE:
        tarif = AMELIORATIONS_FIDELITE[tarif]

    return tarif


def traiter_conducteurs() -> dict[str, str]:
    """Demande les informations de plusieurs conducteurs et retourne un dictionnaire {nom: tarif}."""
    resultats: dict[str, str] = {}
    nb_conducteurs = int(input("Nombre de conducteurs à traiter : "))

    for i in range(1, nb_conducteurs + 1):
        print(f"\n--- Conducteur {i} ---")
        nom = input("Nom du conducteur : ").strip()
        age = int(input("Âge : "))
        annee_permis = int(input("Année d'obtention du permis : "))
        nb_accidents = int(input("Nombre d'accidents responsables : "))
        anciennete = int(input("Ancienneté chez l'assureur (en années) : "))

        resultats[nom] = assurance(age, annee_permis, nb_accidents, anciennete)

    return resultats


# Exemple d'appel direct :
print(assurance(28, 2018, 0, 3, annee_courante=2026))