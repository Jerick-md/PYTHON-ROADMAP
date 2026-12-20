#Like variables, data types define the kind of value a variable can hold. Python has several built-in data types, including:
# - int: for integers
# - float: for floating-point numbers
# - str: for strings
# - bool: for boolean values

#Example of data types:
a = 10 #int
b = 3.14 #float
c = "Hello, World!" #str
d = True #bool

#Display the data types of the variables using the type() function:
print(f"a: {a}, type: {type(a)}") #Output: a: 10, type: <class 'int'>
print(f"b: {b}, type: {type(b)}") #Output: b: 3.14, type: <class 'float'>
print(f"c: {c}, type: {type(c)}") #Output: c: Hello, World!, type: <class 'str'>
print(f"d: {d}, type: {type(d)}") #Output: d: True, type: <class 'bool'>

#This is helpful for understanding what kind of data you are working with and how to manipulate it.
#and also you can use the isinstance() function to check if a variable is of a certain data type. For example:
print(isinstance(a, int)) #Output: True
print(isinstance(b, float)) #Output: True
print(isinstance(c, str)) #Output: True
print(isinstance(d, bool)) #Output: True