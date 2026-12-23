# List comprehension is another way to iterate, unlike normal iteration using for loop
#   that takes a few line of code, list comprehension is a shorter version of this

#Example using normal for loops

'''
n = [1,2,3,4,5]

for i in n:
    print(i, end=' ') #output: 1 2 3 4 5
'''
# or
for i in range(1,5):
    print(i, end=' ') #output: 1 2 3 4 
    
#Using list comprehension

iterate = [x for x in range(1,5)]
print(iterate) #output: [1, 2, 3, 4]
# We use this when we want to make a simple iteration, but for complex iteration use natural use normal loops


#We can also filter age greater than 20 using this 
ages = [21,18,15,22,34,50,60]

filtered_age = [x > 20 for x in ages]
print(filtered_age) #output: [True, False, False, True, True, True, True]

filtered_age = [x for x in ages if x > 20 and x < 50]
print(filtered_age) #output: [21, 22, 34]

#Even or Odd
EvenOrOdd = ['Even' if x % 2 == 0 else 'Odd' for x in ages]
print(EvenOrOdd) #output: ['Odd', 'Even', 'Odd', 'Even', 'Even', 'Even', 'Even']