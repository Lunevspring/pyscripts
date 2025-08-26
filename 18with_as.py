while True:
         try:
             #c = 0
             c = input("введите имя файля, который хотите открыть: ")
             with open( c, 'r', encoding='utf-8') as file:
                 print(file.read())
                 break
         except FileNotFoundError:
                 print("file is not found")