nombreEtudiants = int(input("Donnez le nombre d'etudiants: "))
moyenne = 0.0
notes = []
somme = 0.0

for i in range(nombreEtudiants):
    while True:
        note = float(input(f"Note étudiant {i}: "))
        if 0.0 <= note <= 20.0:
            break
        print("Erreur : la note doit être comprise entre 0 et 20.")
    notes.append(note)
    somme += note

if nombreEtudiants > 0:
    moyenne = somme / nombreEtudiants

print(f"Moyenne de classe: {moyenne}")
print("Numéro de l'Etudiant | note | écart a la moyenne")

for i in range(nombreEtudiants):
    ecart = round(notes[i] - moyenne, 2)
    print(f"{i} {notes[i]} {ecart}")