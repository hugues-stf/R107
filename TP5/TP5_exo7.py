import os
from datetime import datetime

f1 = input("Entrez le nom du premier fichier : ")
f2 = input("Entrez le nom du deuxième fichier : ")

if os.path.isfile(f1) and os.path.isfile(f2):
    taille1 = os.path.getsize(f1)
    taille2 = os.path.getsize(f2)

    mtime1 = os.path.getmtime(f1)
    mtime2 = os.path.getmtime(f2)

    date1 = datetime.fromtimestamp(mtime1)
    date2 = datetime.fromtimestamp(mtime2)

    print(f"Taille de '{f1}' : {taille1} octets (modifié le {date1})")
    print(f"Taille de '{f2}' : {taille2} octets (modifié le {date2})")

    if mtime1 > mtime2:
        print(f"Le fichier le plus récent est '{f1}' (modifié le {date1}).")
    elif mtime2 > mtime1:
        print(f"Le fichier le plus récent est '{f2}' (modifié le {date2}).")
    else:
        print("Les deux fichiers ont exactement la même date de modification.")
else:
    if not os.path.isfile(f1):
        print(f"Le fichier '{f1}' n'existe pas.")
    if not os.path.isfile(f2):
        print(f"Le fichier '{f2}' n'existe pas.")