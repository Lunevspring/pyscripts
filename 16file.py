data = input("enter the text:")

#import os

#path_to_folder = 'home/lunevspring/py/data/text.txt'

file = open('text.txt', 'a') #'w' #'r'

file.write(data + "\n") #print(file.read(4)
                        #for l in file:
                        #print(l, end="")
file.close()