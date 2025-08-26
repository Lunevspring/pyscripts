kort = (6, 0, 6, "p", True, 'culture', 9)
kort1 = 5,2.3,'were',False #это тоже кортеж
kort2 = (5,) #это тоже кортеж

print(kort[0:])#вывести элементы кортежа с 0-го индекса
print(kort.count(6))#вывести количество элементов совпадающих с заданным
print(len(kort))#вывести длину кортежа
print('__________________')

for l in kort:
    print(l)
print('__________________')

spis = [4, 14, 36]
strok = tuple('godd bye')
kort = tuple(spis)
print(strok, kort)