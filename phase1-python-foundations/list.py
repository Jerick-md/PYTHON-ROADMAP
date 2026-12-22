# LIST is data storage or collection of different values in side a [x,x,x] in a single variable, 
#  - Ordered, Immutable, Allow duplicate

#Example

name = ['A','B','C','D']# str
age = [20,21,22,23,24] # int
degree = [2.0, 1.7, 8.0, 4.9] # float

mixValue = ['A', 20, 2.0, name] #a list with mix values and list inside a list

print(f'Name: {name}')
print(f'AGE: {age}')
print(f'Degree: {degree}')
print(f'Mix Value: {mixValue}')

# ADDITIONAL INFO
# There is a other useful method in list such as len(), sum(), max(), min(), sorted(), in and del

print(len(name)) #output: 4
print(sum(age))  #output: 110
print(max(age))  #output: 24
print(min(age))  #output: 20
print(sorted(degree)) #output: [1.7, 2.0, 4.9, 8.0]
print('A' in name) #output: True
del name[1]

#Accessing a list
print(name[0]) #output: A
print(name[1]) #output: B
print(name[-1])#output: D

#List Methods
 # - allow us to manipulate values inside a list 
 
 # x.append() -> add new value at the end of a list Ex: x.append('E')
 # x.extend() -> add multiple values Ex: x.extend(['F', 'G'])
 # x.insert() -> insert value by specify its index Ex: x.insert(1,'H')
 # x.remove() -> remove a value in a list Ex: x.remove('F')
 # x.pop()    -> remove a value by its index Ex: x.pop(1)
 # x.clear()  -> delete all the values inside a list
 # x.count()  -> count how many value appear in a list Ex: x.count('A')
 # x.sort()   -> sort a list 
 # x.reverse()-> reverse a list
 # x.copy()   -> copy a list into new list Ex: newList = x.copy()
 # x.index()  -> return the index of a value Ex: x.index('A') 
 
#Practical 

name.append('E') #output: ['A', 'B', 'C', 'D', 'E']
name.extend(['F','G']) #output: ['A', 'B', 'C', 'D', 'E', 'F', 'G']
name.insert(1,'Z') #output: ['A','Z','B', 'C', 'D', 'E', 'F', 'G']
name.remove('Z') #output: ['A','B', 'C', 'D', 'E', 'F', 'G']
name.pop(1) #output: ['A', 'C', 'D', 'E', 'F', 'G']
name.clear() #output: []
name.count('B') #output: 1
name.sort() 
name.reverse() #output: ['G', 'F', 'E', 'D', 'C', 'A']
name.index('G') #output: 0
newList = name.copy() #output: ['G', 'F', 'E', 'D', 'C', 'A']

print(newList)
 

 