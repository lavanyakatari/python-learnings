#for loop is used to programming itterate through the sequence such as a list,tuple string or range
#and output or performe on each item is used print each element(character) in that word

name = "Lavanya"
for i in name:
    print(i)
#above logic display the every element in that name value

fruits = ['apple','banana','potato','tamoto']
for fruit in fruits:
    print(fruit)

#tuple
colors =('green','yellow','orange')
for color in colors:
    print(color)
#range
for item in range(3):
    print(item)
for item in range(205):
    print(item)
#nested loop
row=10
for i in range(1, row+1):
    for j in range(1, i+1):
        print("*",end=" ")
    print()
for i in range(row,0,-1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()