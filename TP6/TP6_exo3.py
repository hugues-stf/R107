def ajouter_elt(lst=[0, 1, 2], elt=3):
    lst.append(elt)
    return lst

def ajouter_carac(ch="abc", elt="d"):
    return ch + elt

print("Appel 1 ajouter_elt():", ajouter_elt(), "id:", id(ajouter_elt.__defaults__[0]))
print("Appel 2 ajouter_elt():", ajouter_elt(), "id:", id(ajouter_elt.__defaults__[0]))

print("Appel 1 ajouter_carac():", ajouter_carac(), "id:", id(ajouter_carac()))
print("Appel 2 ajouter_carac():", ajouter_carac(), "id:", id(ajouter_carac()))