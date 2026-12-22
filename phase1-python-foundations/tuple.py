#Tuple is a collection that store multiple values within '()' parenthesis
# - Immutable meaning can't modify its value, duplicate allowed

#Example
name = ('A','B','C','A')
print(name)
print(type(name))

# You will get -> TypeError: 'tuple' object does not support item assignment <-, if u try to modify its value
#name[1] = 'R'
#print(name)

#Tuple Methods
# - has two method, count() and index()

print(name.count('A')) #output 2
print(name.index('B')) #output 1