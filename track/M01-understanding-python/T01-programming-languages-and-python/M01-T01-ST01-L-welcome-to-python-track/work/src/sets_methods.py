# Complete Set Methods 
# Important Set Operators

# union - | operater can also be used 
cars = {"MCQueen", "Sally", "Mater"}
cars2 = {"Merz", "BMW", "Porsche"}
print(cars.union(cars2))

# Intersection() - & operater can also be used 
cars = {"MCQueen", "Sally", "Mater"}
cars2 = {"Merz", "BMW", "Porsche"}
print(cars.intersection(cars2))

# difference - '-' operater can also be used
cars = {"MCQueen", "Sally", "Mater"}
cars2 = {"Merz", "BMW", "Porsche"}
print(cars.difference(cars2))
print(cars2-cars)

# Symmetric_differnce() - ^ operater can also be used 
cars = {"MCQueen", "Sally", "Mater"}
cars2 = {"Merz", "BMW", "Porsche"}
print(cars.symmetric_difference(cars2))

# Update()
cars = {"MCQueen", "Sally", "Mater"}
cars2 = {"Merz", "BMW", "Porsche"}
cars.update(cars2)
print(cars)

# Discard()
cars = {"MCQueen", "Sally", "Mater"}
cars2 = {"Merz", "BMW", "Porsche"}
cars.discard("Mater")
print(cars)

# Remove()
cars = {"MCQueen", "Sally", "Mater"}
cars2 = {"Merz", "BMW", "Porsche"}
cars.remove("Mater")
print(cars)

# Differnece_update()
cars = {"MCQueen", "Sally", "Mater"}
cars2 = {"Merz", "BMW", "Porsche"}
cars.difference_update(cars2)
print(cars)

# Intersecction_update
cars = {"MCQueen", "Sally", "Mater"}
cars2 = {"Merz", "BMW", "Porsche"}
cars.intersection_update(cars2)
print(cars)

# Symmeteric_differnece_update()
cars = {"MCQueen", "Sally", "Mater"}
cars2 = {"Merz", "BMW", "Porsche"}
cars.symmetric_difference_update(cars2)
print(cars)

# isdisjoint()
cars = {"MCQueen", "Sally", "Mater"}
cars2 = {"Merz", "BMW", "Porsche"}
print(cars.isdisjoint(cars2))

# issubset()
cars = {"MCQueen", "Sally", "Mater"}
cars2 = {"Merz", "BMW", "Porsche","MCQueen", "Sally", "Mater"}
print(cars.issubset(cars2))

# IsSuperset()
cars = {"MCQueen", "Sally", "Mater"}
cars2 = {"Merz", "BMW", "Porsche","MCQueen", "Sally", "Mater"}
print(cars.issuperset(cars2))

# Frozenset()
cars = frozenset({"MCQueen", "Sally", "Mater"})
print(cars,type(cars))

# frozenSet Methods()
# union()
cars = frozenset({"MCQueen", "Sally", "Mater"})
cars2 = frozenset({"Merz", "BMW", "Porsche"})
print(cars.union(cars2))

# Intersection()
cars = frozenset({"MCQueen", "Sally", "Mater"})
cars2 = frozenset({"Merz", "BMW", "Porsche"})
print(cars.intersection(cars2))