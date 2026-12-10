#INDEXING
s="Python"
print(s[3])
print(s[0])


#NEGATIVE INDEXING
s="Python"
print(s[-1])
print(s[-6])


#SLICING
s="Python"
print(s[1:4])
print(s[:4])
print(s[2:])
print(s[::2])
print(s[::-1])


#IMMUTABLE
#s="Python"
#s[0]="J"


#CONCATENATION
first="Hellow"
second="world"
print(first+" "+second)


#REPETITION
print(" Hi " *3)


#MEMBORSHIP OPERATOR
s="Python"
print("Py"in"Python")
print("java"not in"Python")


#STRINGMETHODS=
#upper()
s="python"
print(s.upper())

#lower()
s="PYTHON"
print(s.lower())

#capitalize()
s="python"
print(s.capitalize())

#title()
s="hello world"
print(s.title())

#swapcase()
s="pYtHoN"
print(s.swapcase())

#replace()
s="python"
print(s.replace("python","java"))

#count()
s="banana"
print(s.count("a"))

#find()
s="python"
print(s.find("t"))

#index()
s="python"
print(s.index("t"))

#startwith()
s="python"
print(s.startswith("py"))

#endswith()
s="python"
print(s.endswith("on"))

#strip()
s=" python "
print(s.strip())

#lstrip()
s=" python "
print(s.lstrip())

#rstrip()
s=" python "
print(s.rstrip())

#split()
s="python java c"
print(s.split())

#join()
s=["python","java","c"]
print(" ".join(s))

#isalpha()
s="python"
print(s.isalpha())

#isdigit()
s="1234"
print(s.isdigit())

#isalnum()
s="java123"
print(s.isalnum())

#isspace()
s="python"
print(" ".isspace())

##Escape characters
print("hello\nworld")
print("Hello\tworld")

##f-string
name="jhon"
age=20
print(f"My name is {name} and i am {age} years old")
A=10
B=10
print(f"sum {A+B}")


