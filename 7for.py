for l in range(4,14,4):
    if l == 12:
        break

for h in range(4,14,4):   
    if h % 6 == 0:
        continue
    print(h)