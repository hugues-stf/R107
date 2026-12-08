def compter_lettres(noms: list[str]) -> dict[str, int]:
    """Compte les occurrences de chaque lettre dans une liste de noms, triées par ordre alphabétique."""
    compteur: dict[str, int] = {}

    for nom in noms:
        for car in nom.lower():
            if car.isalpha():
                compteur[car] = compteur.get(car, 0) + 1

    return {lettre: compteur[lettre] for lettre in sorted(compteur)}


print(compter_lettres(["Alice", "Bob", "Charlie"]))