liste = ['a', 450, 3.14, True, "Hello"]

#          0   1    2     3     4
#         -5  -4   -3    -2    -1

print(liste)
print(liste[2])
print(liste[-2])

liste[3] = False
indice = liste.index(450)
print(f"indice de 450 : {indice}")
# indice = liste.index(200)
# print(indice)

print(f"longueur : {len(liste)}")

liste = [1,4,6,3,1,9,4,3,1]
print(liste)
print(f"nb de 1 : {liste.count(1)}")
print(f"nb de 4 : {liste.count(4)}")
print(f"nb de 2 : {liste.count(2)}")

print =[10,20,30]
liste.append(40)
print(liste)
liste.extend([50,60])
print(liste)
liste.insert(2, 25)
print(liste)

liste= [10,20,30,40,50,60]




