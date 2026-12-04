chaine = input("Entrez un mot ou une phrase: ")

epuree = "".join(c.lower() for c in chaine if c.isalpha())

if epuree == epuree[::-1]:
    print("C'est un palindrome !")
else:
    print("Ce n'est pas un palindrome.")