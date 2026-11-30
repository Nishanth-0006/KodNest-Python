print(hash(2))

x = "Python "
print(hash(x))

# Hashing in sets
s = {1, "python"}
# print(hash(s))



# Hash collision
a = 1
b = 1.0
print(hash(a))
print(hash(b))
print(a == b)
print(a is b)

# Coustom Hashing in sets
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
p1 = Person("John", 30)
p2 = Person("John", 30)
print(p1 == p2)
print(hash(p1))
print(hash(p2))





