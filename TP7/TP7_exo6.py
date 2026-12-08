SCORES_SCRABBLE: dict[str, int] = {
    "A": 1, "B": 3, "C": 3, "D": 2, "E": 1, "F": 4, "G": 2, "H": 4,
    "I": 1, "J": 8, "K": 10, "L": 1, "M": 2, "N": 1, "O": 1, "P": 3,
    "Q": 8, "R": 1, "S": 1, "T": 1, "U": 1, "V": 4, "W": 10, "X": 10,
    "Y": 10, "Z": 10,
}


def scrabble_score(mot: str) -> int:
    """Calcule le score d'un mot au Scrabble (0 si vide ou sans lettres)."""
    if not mot:
        return 0

    total = 0
    for car in mot.upper():
        total += SCORES_SCRABBLE.get(car, 0)

    return total


def scrabble_scores_mots(*mots: str) -> dict[str, int]:
    """Retourne un dictionnaire {mot: score} pour un nombre quelconque de mots."""
    return {mot: scrabble_score(mot) for mot in mots}


print(scrabble_score("BONJOUR"))   # 16
print(scrabble_score("CHIEN"))     # 10
print(scrabble_score("QUARTZ"))    # 22
print(scrabble_score("ABC"))       # 7
print(scrabble_score("   "))       # 0
print(scrabble_score(""))          # 0
print(scrabble_scores_mots("BONJOUR", "CHIEN", "QUARTZ"))