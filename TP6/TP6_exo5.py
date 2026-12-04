import unicodedata

def supprimer_accents(texte):
    # Décompose les caractères accentués (NFD) puis retire les marques diacritiques (Mn)
    normalise = unicodedata.normalize("NFD", texte)
    return "".join(c for c in normalise if unicodedata.category(c) != "Mn")

def nettoyer_texte(texte):
    sans_accents = supprimer_accents(texte)
    return "".join(c.lower() for c in sans_accents if c.isalpha())

def est_palindrome(texte):
    epure = nettoyer_texte(texte)
    return epure == epure[::-1]

saisie = input("Entrez un mot ou une phrase : ")
if est_palindrome(saisie):
    print("C'est un palindrome !")
else:
    print("Ce n'est pas un palindrome.")