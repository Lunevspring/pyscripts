l = [4, 14, 36, False, "kreal"]

for k in l:
    k *= 2
    print(k)

spis = []
i = 0
while True:
    n = input("length: ")
    if n.isdigit() is True:
        n = int(n)
        break
    else:
         print ("введите число:")

while i < n:
    strok = "index number" + str(i + 1) + ":"
    spis.append(input(strok))
    i += 1

print(spis)