def f(a):
    print('hi')

f("ha")
f(4)
f(True)
f(4.5)

print('__________________')

def sum(a,b):
    s = a + b
    print("s =", s)
    #return s

sum(4.5, 5)
sum("h", "i")
#s = sum(5,5)
#print (s)

print('__________________')

def min1(l):
    min1 = l[0]
    for i in l:
        if i < min1:
            min1 = i
    print(min1)

n1 = [4, 3, 5, 6, 7, 1.2, 2]
min1(n1)

print('__________________')

a = lambda m, n: m * n
print(a(7, 8))