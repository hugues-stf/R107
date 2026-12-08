ventes = {"Dupont": 14, "Hervy": 19, "Geoffroy": 15, "Layec": 21}


def total_ventes(dico_ventes: dict[str, int]) -> int:
    """Retourne le nombre total de ventes."""
    return sum(dico_ventes.values())


def meilleur_vendeur(dico_ventes: dict[str, int]) -> list[str] | str:
    """Retourne le nom du vendeur ayant le plus de ventes (ou la liste en cas d'ex-aequo)."""
    if not dico_ventes:
        return []

    max_ventes = max(dico_ventes.values())
    gagnants = [nom for nom, nb in dico_ventes.items() if nb == max_ventes]

    return gagnants[0] if len(gagnants) == 1 else gagnants


print("Total des ventes :", total_ventes(ventes))
print("Meilleur vendeur :", meilleur_vendeur(ventes))

ventes_ex_aequo = {"Dupont": 21, "Hervy": 19, "Geoffroy": 15, "Layec": 21}
print("Ex-aequo :", meilleur_vendeur(ventes_ex_aequo))