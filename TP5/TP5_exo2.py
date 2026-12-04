notes = []
coeffs = []

for i in range(1, 6):
    ligne = input(f"Veuillez entrer la note du module {i} et le coefficient correspondant : ")
    parties = ligne.split()
    note = float(parties[0])
    coeff = int(parties[1])
    notes.append(note)
    coeffs.append(coeff)

somme_ponderee = sum(n * c for n, c in zip(notes, coeffs))
somme_coeffs = sum(coeffs)
moyenne = somme_ponderee / somme_coeffs

print(f"Moyenne générale : {moyenne:.2f}")

if moyenne > 10 and all(n >= 8 for n in notes):
    print("L'étudiant est admis.")
else:
    print("L'étudiant n'est pas admis.")