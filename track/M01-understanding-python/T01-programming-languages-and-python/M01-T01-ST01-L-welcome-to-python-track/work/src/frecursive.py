# Python Recursion 
# def display(n):
#     if n > 5:
#         return
#     print(n)
#     display(n+1)
# display(1)

# 2.
# def count(n):
#     if n == 0:
#         return
#     print(n)
#     count(n-1)
# count(3)  #3 2 1

# 3. Fibbonacci series
def fib(n):
    if n <= 1:
        return n 
    return fib(n-1) + fib(n-2)
for i in range(11):
    print(fib(i))
""" output 
0
1
1
2
3
5
8
13
21
34
55"""

#4.  factorial 
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

print(factorial(5))


# to find squares list for [1,2,3,4] using map()
list1 = [1,2,3,4]
def square(x):
    return x*x
sq = list(map(square, list1))
print(sq)

#using lambda func()
sq = list(map(lambda x: x * x, list1))

print(sq)
