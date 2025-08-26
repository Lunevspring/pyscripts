m = set('hello')
print(m)

print('__________________')

m = {4, 5, 4, 5, 8, 7}
m.add(44)
m.update(['34', True, 4, 6.2])
m.remove(True)
m.pop()
#m.clear()
print(m)

print('__________________')

n = [5, 7, 86, 8, 7]
n = set(n)
print(n)

print('__________________')

f = frozenset([5, 7, 86, 8, 7, '34', True, 4, 6.2, 5, 'hello'])
print(f)