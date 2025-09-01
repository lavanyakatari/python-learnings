#loop are used to repeadtily excute code as long as condition true or specific number of times 
#while (intilization,condition,increment/decrement)

a = 1
while a<10:
    print(a)
    a +=1
a=5
while a<55:
    print(a)
    a +=5
a= 5
while a>0:
    print(a)
    a -= 1

# exam= 185
# while exam<=225:
#     print(exam)
#     if exam==200:
#         break
#     exam +=1
exam = 185
while exam<=225:
    print(exam)
    if exam == 200:
        break
    exam +=1
# contine is used for that specfic value have to skip now i want skip 10 so i can use continue

mem = 1
while mem<=21:
    mem +=1
    if mem==10:
        continue
    print(mem)
    