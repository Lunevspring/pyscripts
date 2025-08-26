x=0
while x ==0:
     try:
         x = int(input("enter the number:"))
         x += 5
         print(x)
     except ValueError:
         print("input the number!")