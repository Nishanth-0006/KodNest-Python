# Dictionaries - {Key: Value} - Key Value Pairs
# Key is immutable and value can be anything
# Value is mutabble
dict1 = {
    "Name":"John", 
    "age":"16",
    "City":["Winterfell","Dragonland"], 
   }
print(dict1)
print(type(dict1))
print(dict1.items())
print(dict1.keys())
print(dict1.values())
print(dict1["Name"])
print(dict1["age"])

# Constructor
stu_info = name = dict(name = "John", age = 16, city = "Winterfell")
print(stu_info)
stu_info["Class"] = 11
print(stu_info)
stu_info["Class"] = 12
print(stu_info)
stu_info.update({"Class": 10})
print(stu_info)
stu_info.pop("age")
print(stu_info)
stu_info.popitem()
print(stu_info)
del stu_info["city"]
print(stu_info)
stu_info.clear()
print(stu_info)
del stu_info
# print(stu_info)

# Loops Dicts 
dict2= {"name":"john",
    "age":"90",
    "city":["NewYork","NewJersey","Auckland"]
    }
for i in dict2.values():
        print(i)

# Dict Methods
dict3 = {
    "Name":"John", 
    "age":"16",
    "City":["Winterfell","Dragonland"], 
    "Salary":"900000",
   }
print(dict3.get("Name"))
print(dict3.get("Salary"))
# FromKeys
print(dict3.fromkeys(["Name", "age"]))
# SerDefault
print(dict3.setdefault("Name", "Nishanth"))
# Copy
dict4 = dict3.copy()
print(dict4)