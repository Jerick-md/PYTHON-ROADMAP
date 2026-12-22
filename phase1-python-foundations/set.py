# Set is another collection of multiple value and use {} curly braces
# Immutable and no duplicate, and unordered

#Example 
Name = {'A','B','C','D'}

print(Name)
print(type(Name))

#Set methods
# x.add()          -> add value at the end 
# x.update([])     -> add multi value
# x.remove()       -> remove by value
# x.discard()      -> remove value no error if missing
# x.pop()          -> remove value
# x.copy()         -> copy its values
# x.clear()        -> remove all values

#Set operation
# |               -> combine two set
# &               -> gets value that exist in both set
# -               -> gets the value in set1 that doesn't exist in set2
# ^               -> gets elements that are not shared by both sets.

#Practice
Set1 = {1,2,3,4,5}
Set2 = {6,7,8,9,10}

Set1.add(7)              #output: {1, 2, 3, 4, 5, 7}
Set1.update([8,9,10])    #output: {1, 2, 3, 4, 5, 7, 8, 9, 10}
Set1.discard(10)         #output: {1, 2, 3, 4, 5, 7, 8, 9}

print(Set1)

print(Set1 | Set2)       #output: {1, 2, 3, 4, 5, 7, 8, 9, 10}
print(Set1 & Set2)       #output: {8, 9, 7}
print(Set1 - Set2)       #output: {1, 2, 3, 4, 5}
print(Set1 ^ Set2)       #output: {1, 2, 3, 4, 5, 6, 10}

