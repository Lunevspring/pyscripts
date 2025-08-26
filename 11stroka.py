stroka = 'I`M faster ,fuck ,bOy'
ch = stroka.split(' ,')
print(stroka[0])
print(len(stroka))#длина строки
print(stroka.count('f'))#совпадения с указанным элементом 
print(stroka.upper())#делает всю строку в верхнем регистре 
print(stroka.isupper())#проверка на соответствие всей строки верхнему регистру
print(stroka.islower())#проверка на соответсвие всей строки нижнему регистру 
print(stroka.lower())#делает всю строку в нижнем регистре
print(stroka.capitalize())#привести каждый первый символ в верхний регистр, остальные в нижний
print(stroka.find('f'))#поиск определенных символов в строке, возвращает индекс найденных символов
print(stroka.split(','))#разбить строку по определенному символу 
print(ch[1])
print("______________________")

for i in range(len(ch)):
    ch[i] = ch[i].capitalize()

print(ch)
print("______________________")

j = ", ".join(ch)
print(j)
print("______________________")

stroka = 'i`ve got a bad one'
print(stroka[0:14])#вывести с 0-го индекса до 14-го
print(stroka[14:])#вывести с 14-го до конца
print(stroka[11:-1])#вывести с 11-го до предпоследнего(обратная нумерация)
print(stroka[0:14:4])#вывести с 0-го до 14-го с шагом 4
print("______________________")

spisok = [3, 4.5, "srt", True, 14]
print(spisok[2:])
print(spisok[2:-1])
print(spisok[0:5:2])
print('____________________')

cars = 'bmw, volvo, kia'
models = cars.split(', ')

for n in range(len(models)):
    models[n] = models[n].capitalize()
print(cars)
print(models)
print(models[2])

ob = ', '.join(models)
print(ob)
print("__________________")

news = "Today is gonna be good day!"
print(news[0:17])
print(news[18:27])
print(news[0:27:2])
print(news[::-1])#вывести всю строку в обратном порядке с шагом -1 