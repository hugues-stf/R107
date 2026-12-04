# a) & b)
L1 = [0] * 3
print("L1 :", L1, "| type :", type(L1), "| id :", id(L1))
for idx, val in enumerate(L1):
    print(f"  élém[{idx}] : {val}, type={type(val)}, id={id(val)}")

# c) & d)
L1[1] += 1
print("Après L1[1] += 1 :", L1, "| type :", type(L1), "| id :", id(L1))
for idx, val in enumerate(L1):
    print(f"  élém[{idx}] : {val}, type={type(val)}, id={id(val)}")

# e)
ch = "machaine"
print("ch :", ch, "| type :", type(ch), "| id :", id(ch))
for idx, c in enumerate(ch):
    print(f"  car[{idx}]='{c}' : type={type(c)}, id={id(c)}")