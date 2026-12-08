from statistics import mean, median, stdev

Ventes = {
    "janvier": [120, 140, 160, 180],
    "février": [110, 130, 150, 170],
    "mars": [100, 120, 140, 160],
    "avril": [90, 110, 130, 150],
}


def _resume_stats(valeurs: list[float | int]) -> tuple[float, float, float]:
    moy = round(float(mean(valeurs)), 2)
    med = round(float(median(valeurs)), 2)
    ecart = round(float(stdev(valeurs)), 2) if len(valeurs) > 1 else 0.0
    return (moy, med, ecart)


# Version 1
def calculer_statistiques(dico_ventes: dict[str, list[int]]) -> dict[str, tuple[float, float, float]]:
    """Retourne un dictionnaire {mois: (moyenne, médiane, écart-type)}."""
    return {mois: _resume_stats(valeurs) for mois, valeurs in dico_ventes.items()}


# Version 2 : ajoute de nouveaux mois sans écraser les mois existants
def calculer_statistiques_v2(
    dico_ventes: dict[str, list[int]], **nouveaux_mois: list[int]
) -> dict[str, tuple[float, float, float]]:
    """Calcule les stats en ajoutant d'éventuels nouveaux mois."""
    donnees = dict(dico_ventes)
    for mois, valeurs in nouveaux_mois.items():
        if mois not in donnees:
            donnees[mois] = valeurs
    return {mois: _resume_stats(valeurs) for mois, valeurs in donnees.items()}


# Version 3 : met à jour la liste des ventes si le mois existe déjà, sinon l'ajoute
def calculer_statistiques_v3(
    dico_ventes: dict[str, list[int]], **mois_modifies: list[int]
) -> dict[str, tuple[float, float, float]]:
    """Actualise ou ajoute les ventes par mois, puis calcule les statistiques."""
    donnees = dict(dico_ventes)
    for mois, valeurs in mois_modifies.items():
        donnees[mois] = valeurs
    return {mois: _resume_stats(valeurs) for mois, valeurs in donnees.items()}


print("V1 :", calculer_statistiques(Ventes))
print(
    "V2 :",
    calculer_statistiques_v2(
        Ventes,
        mai=[200, 220, 240, 260],
        juin=[210, 230, 250, 270],
        mars=[200, 120, 140, 160],  # ignoré car déjà présent en V2
    ),
)
print(
    "V3 :",
    calculer_statistiques_v3(
        Ventes,
        janvier=[190, 110, 30, 150],  # mis à jour en V3
        mai=[200, 220, 240, 260],
    ),
)