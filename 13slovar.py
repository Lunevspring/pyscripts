slovar = {'code': 'ru', 'name': 'russian', 'population': '146 million' }
print(slovar)

print('__________________')
slovar = dict(code='eu', name='UK', language='eng')
print(slovar)

print('__________________')
for k, i in slovar.items():
    print(k,'-',i)

print('__________________')

slovar.update(name = 'OAE')
print(slovar.get('language'))
slovar.pop('code')
slovar.popitem()
print(slovar.keys())
print(slovar.values())
print(slovar.items())
slovar['name'] = 'OAE'
#slovar.clear() очищает весь словарь
print(slovar)

print('__________________')

person = {
    'user1': {
        'fisrtname': 'kirill',
        'lastname': 'lunev',
        'age': 26,
        'address': ['taganrog', 'severnaya', '161'],
        'grades': {'devops': 'junior', 'analytics': 'trainee'}
          },
    'user2': {
    }
} 

print(person['user1']['address'][0])
print("___________________________")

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
klass.update(person) == name_changes
print(klass.keys())#получить список ключей словаря
print(klass.values())#получить список значений ключей словаря
print(klass.items())#получить ключи и значения словаря

