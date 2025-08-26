name = input('введите имя: ')
progress_person = input('введите успеваемость:')
number = input ('введите номер кабинета:')
smena_number = input('введите номер смены:')

klass = {'person': name, 'progress': progress_person, 'office': number, 'smena': smena_number}
Klass = dict(person='name', progress='a', office='№')#создание словаря через dict

for i,k in klass.items():
    print(i, "-", k)
print('____________')

klass.pop('smena')#удаляет определенный элемент по ключу
klass.popitem()#удаляет последний элемент
print(Klass['office'], Klass['person'])#вывести элемент по ключу
print(klass)
print(klass.get('office'))#вывести элемент по ключу
name_changes = input('замена имени:')
klass.update(person=name_changes)
klass['progress']='higher'
print(klass.keys())#получить список ключей словаря
print(klass.values())#получить список значений ключей словаря
print(klass.items())#получить ключи и значения словаря