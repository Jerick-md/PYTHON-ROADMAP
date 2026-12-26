# As a programer we want to make our code more readable for able to understand by other programmer 
# We use define function to make a reusable code able us to not repeatable type one by one a certain of code
# When defining a code we use 'def name_Of_function(): '

#Example display a name 'Arman'

def displayName(): #this a function
    print('Arman he is drunk') #output: Arman

displayName() #We call a function name, if you didn't call a function then nothing will happen

#Fucntion with parameters
# parameters in function is also called argument
def addition(a,b):
    print(f'result: {a+b}')
addition(2,1) #you can input whatever you want number of a and b argument or parameter
addition(100,3)
#You can't add string and integer


#Using *args and **kwargs 
# *args -we can have a multiple values to work with
def sumFunction(*args): #you can put anyname such as *sumRaw etc...
    print(sum(args))
    
sumFunction(1,2,3,4,5) #output: 15

#**kwargs – accepts multiple keyword arguments as a dictionary
def studenInfo(**student):
    print(student)
studenInfo(name='Ric', course='BSCS') #output: {'name': 'Ric', 'course': 'BSCS'}


#Return Type
# -is the data type of the value that a function sends back to the part of the program that called it
# -> data type: is called Type hint to indicate what type of value your function is expected to return
def returnType(a: int, b: int) -> int:
    return a + b

v = returnType(2,5)
print(v)
print(type(v))


 





