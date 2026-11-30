#function overloading - same name diffrent parame
def add(a, b):    
    print(a + b)

def add(a, b,     c):
    print(a + b +c)

def add(a, b, c, d):
    print(a + b +c +d)

# add(1,2) # 3
# add(1,2,3) #6
add(1,2,3,4) #10

# Python does not support function overloading
# The last function definition will overwrite the

# default arguments
def add(a, b=0, c=0, d=    0):
    print(a + b +c+ d)

# add() # Error : missing required posit
add(100) # 100 (100+0+0+0)
add(1,2) # 3 (1+2+0+0)
add(1,2,3) #6 (1+2+3+0)
add(1,2,3,4) #10 (1+2+3+4)

# *args = *(0 ... infinity)
def add(*args):
    print(sum(args))

add(1,2) # 3
add(1,2,3) #6
add(1,2,3,4) #10
add()

# ** kwargs = ** {key:value, key:value}
def add( ** kwargs):
    print(kwargs)

add(a=1,b=2) # {a:1,b:2}