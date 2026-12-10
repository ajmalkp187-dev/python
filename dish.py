d={
    "Name":"Nik",
    "Age":20
}
d["City"]="Delhi"
print(d)


d={
    "Name":"Nik",
    "Age":20
}
d["Age"]=25
print(d)


d={"a":1,"b":2,"c":3}
d2=list(d.items())
print(d2)


d={"a":1,"b":2,"c":3}
print(len(d))


d={
    "Name":"Nik",
    "Age":20
}
print(d.get("Salary"))

s={
    "Name":"Rahul",
    "Mark":{
        "Maths":90,
        "Science":85
    }
}
print(s["Mark"]["Science"])
s["Mark"]["Maths"]=95
print(s)


s={
    "Name":"Rahul",
    "Mark":{
        "Maths":90,
        "Science":85
    }
}
s["Mark"] ["English"]=88
print(s)
del d["Mark"][""]

