#type of arguments
# def greet(name,age,place):
#     print(f"my name is {name} and iam {age} years old and iam from {place}")

#positional arguments
# greet("jhon",20,"ekm")    

# key word arguments
# greet(age=24,name="jhon",place="ekm")

#default arguments
# def greet(name,age,place="no place"):
#         print(f"my name is {name} and iam {age} years old and iam from {place}")

# greet("jhon",24)
# greet("jhon",24,"pkd")

#Variable length argument
#arbitary argument
# def sum(*a):
#     print(a)
# sum(1,2,3,4,5,6,7)   

def sum(*a):
    sum=0
    for i in a:
        sum+=i
    print(sum)
sum()      




