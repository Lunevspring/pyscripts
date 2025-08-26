x = 0
while x == 0:
     try:
         b = int(input("введите делимое:"))
         c = int(input("введите делитель:"))
         x = b / c
         x = int(x)
         print(x)
     except ZeroDivisionError:
         print("деление на ноль!")
     except ValueError:
         print("вы ввели что-то не так!")
     #else:
         #print("выполнится, если except не выполнится")
#finally:
    #print("что-то, что выполнится в любом случае")