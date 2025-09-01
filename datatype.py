
name ="Lavanya"
print(type(name))
age = 25
print(type(age))

cities = '''Hyd,Gnt,Kphb'''
states = """ap,ts,gj"""
print(cities)
print(type(states))

#complex DataType
#one Real part one imaginary part is called complex datatype 3 is REAL Part 4j is imaginary part
example_complex = 3+4j
print(type(example_complex))


#sequence Datatype
#List

my_list=["Lavanya",0.005,23,{"fruit":"apple"},True]

#list is mutable 
my_list[0]="welcome to Python"
print("this is output from list",my_list[0])
print(my_list[1])
print(my_list[2])
print(my_list[3])
print(my_list[4])
print(type(my_list))

# TUPLE
#Tuple is imutable

tuple_example=(10,"tuple",20.5,True)

# tuple_example[0]="lavanya" it didn't chnage the value
print(type(tuple_example))
print(tuple_example[0])

#range is function and LIST AND TUPLE are DATA_TYPE
#we can use mostly loops

numberofseq = list(range(0,99))

print(numberofseq)

numberseqfive=list(range(0,99,5))
#1 to 98 seq 5 Like 5,10,15
print(numberseqfive)

#negative Indexing
tuple_example=(10,"tuple",20.5,True)
print(tuple_example[-2])

#negative range

negtiverange=list(range(-20,0))
print(negtiverange)

#Dict both list and dict same but key value pair in order in list but not in dict

userdict={
    "name":"Lavanya",
    "age":24,
    "job":"software",
    "emp":True
}

print(userdict["name"])
#diff b/w dict and list in list we call order like 0,1,2 in dict we call key name
print(userdict["job"])

#set it filter the duplicate values
fruits={"banana","apple","gova","grapes",1,1,"grapes"}
#in set we can add method
fruits.add("papay")
#we can remove the list also
fruits.remove("grapes")

print(fruits)

#frozenset are immutable aprt from that it's like as set
new_fruits=frozenset({'apple','banana','grape',11,12,11,'apple'})
print(new_fruits)

#bool Data  types
True,False
print(bool(0))
print(bool(1))

x=10
y=20
print("x is greater than y",x > y)
print("x is less than y",x < y)

#The byte datatype in python represent a sequence of integers,where each integer in the range
#of 0-255 it can't directly store a string as its element but it can store the byte-encoded representation of string
#range below 254

#bytes are immutable

sample_bytes=bytes([250,30,40,50])+b"lavanya"
print(sample_bytes[4])
print(type(sample_bytes))
print(sample_bytes[0])

#bytearray is mutable
sample_byte=bytearray([250,30,20])+b"Lavanya"
sample_byte[0]=200
print(sample_byte[0])

#memory view is a built-in class that provided acess the memory of an object without copying the data
#this is particular usefully when working with large datasets

#memory view data type are used to transfer the data from one programe to another without coping data


#none

abc=None
print(type(abc))











