import time

n = int(input("Entrez un nombre entier positif : "))

print("\n--- Version avec FOR ---")
for i in range(n, -1, -1):
    print(i)
    time.sleep(1)

print("\n--- Version avec WHILE ---j")
i = n
while i >= 0:
    print(i)
    time.sleep(1)
    i -= 1