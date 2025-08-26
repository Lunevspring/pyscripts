per = int(input())

boo = True

if boo or per == 7:
    print("per is false")
elif per == 6:
    print("yes")
else:
    print("per is true")

if boo and per > 6:
    print("f")
    if not boo:
        print ("t")
else: 
    print("e")

if per > 5:
    print("true")
    if per > 6:
        print("true x2")