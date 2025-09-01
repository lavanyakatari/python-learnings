#operators in python are special symbols or keywords used to performe operations on variables
# or values 2+3 = 5 + is an operator 2,3 are operands 
#arithmatic (+,-,*,/,//(floor division),modulus(%),exponention(**))

a=10
b=4
print(a/b)  # out put :2.5

a=10
b=4
print(a%b) #output : 2 module

a=10
b=4
print(a//b) #output : 2 fllor division will take lowest value after divison

#comparasion (==,!=,<,>,<=,>= we can get output by using boolean values)
#assignment ( x=3 ,x-=3 => x=x-3,x //=3 => x//3, x%=3 => x=x%3)
# we call it as compond operators(x=10 , x = x+20 )
a=30
a += 30
print(a) #output 60
#logical
a=10
b=10

print(a and b)

a= True
b= False
print (a or b)
#bitwise [ computer understand binary language only (0,1,1,0)] bits and 
# it have 8 bits  is called one byte

#number to binary
print(bin(0))
print(bin(1))
print(bin(2))
print(bin(3))
print(bin(4))

a= 486
print(bin(a))

#conditional statements
#in python conditioanl staments allow you to control the follow of your programe based on condition
#there are three main types of conditional statements if,if-else ,if-elif-else|
if 20 < 10:
    print("20 is less than 10")
# if-else
if 40 > 50:
    print("40 is greater than 50")
else:
    print("50 is greater than 40")

#elif
if 20 > 40:
    print("20 is greater than 40")
elif 10 > 20:
    print("10 is greter than 20")
elif 30<20:
    print("30 is less than 20")
else:
    print("elif condition satisified")

# and ,or ,not

a= 10
b=10
if a and b:
    print("both are same")
else:
    print("a is greater tah b")
# or
a=2
b=5
if a or b:
    print("a is 2 and b is 5")
else:
    print("both are wrong")

# age example
age =18
if(age >=18) and (age<18):
    print("age is 18")
else:
    print("age is not declare")
if(age<19) or (age==18):
    print("age is 18")
if not(age==18):
    print("your not at 19 years")
else:
    print("your 18 years old")