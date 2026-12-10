t=(10,)
print(t,type(t))

t=('a','b','c')
print(t[1])
print(t[-1])


t=(10,20,30,40)
print(t[1:3])

#given questions
t1=(1,2,3)
t2=(1,2,3)
print(t1+t2)

t1=(1,2,3,4,5)
print(t1[::-1])

t1=(10,20,30,40)
l=list(t)

a=[1,2,3,4]
a.append(5)
print(a)

l=[1,2,3,4]
l.insert(1,5)
print(l)


l=[1,2,3,4]
l.extend([6,7])
print(l)
l.pop(0)
print(l)


t=('apple','banana','cherry')
a,b,c=t
print(a)
print(b)
print(c)


t=(1,2,2,4)
print(t.count(2))
print(t.index(4))

s={1,2,3,4}
s=set()
print(s)


d={"Name":"Ajmal",
   "Age":21,
   "Place":"Pmna"
   }
d["Age"]=23
print(d)
d["City"]="Anamangad"
print(d)
d.pop("Age")
print(d)
d.popitem()
print(d)
del d["Name"]
print(d)