#A lambda is a small, anonymous function. You use it when you need a simple function written in one expression.
add = lambda a, b: a + b

print(add(5, 3)) #output: 8
print(type(add)) #output: <class 'function'>

# map()
numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda x: x ** 2, numbers))

print(squares)

# filter()
numbers = [1, 2, 3, 4, 5, 6]

even = list(filter(lambda x: x % 2 == 0, numbers))

print(even)

