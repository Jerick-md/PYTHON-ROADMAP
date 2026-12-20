#Variable is like a container that store data values, think of it like a box that can be used to stored toys then retrieve later when it needed.
#Variable can be any charater, number or underscore but it cannot start with a number. Variable names are case sensitive.
#When declarating a variable, you can assign a value to it using the assignment operator (=). For example:
#And also there is a different like snake_case and camelCase. Snake case is when you use underscores to separate words in a variable name, 
    # while camelCase is when you capitalize the first letter of each word except for the first word. For example, "my_variable" is snake_case and "myVariable" is camelCase.
    #and PascalCase is when you capitalize the first letter of each word. For example, "MyVariable" is PascalCase.


#Example of variable declaration and assignment:
my_variable = 10 #snake_case  
MYvariable = 20 #camelCase
MyVariable = 30 #PascalCase, THis my favorite way of declaring a variable because it looks clean and easy to read.

a,b,c = 1,2,3 #You can also declare multiple variables in one line using comma separated values.
print(f"a: {a}, b: {b}, c: {c}") #Output: a: 1, b: 2, c: 3

# And display the value of the variable using the print() function:
print(f"my_variable: {my_variable}") #Output: 10
print(f"MYvariable: {MYvariable}") #Output: 20
print(f"MyVariable: {MyVariable}") #Output: 30

#Reminder that theres a a keyword in python that you cannot use as a variable name, for example "if", "else", "while", "for", "def", "class", etc.

#Some Error Variable names cannot start with a number. For example:
#10 = my_variable #This will raise a SyntaxError because variable names cannot start with a number.
#10my_variable = 10 #This will also raise a SyntaxError because variable names cannot start with a number.
#$my_variable = 10 #This will raise a SyntaxError because variable names cannot start with a special character.

"""
DAY 1: Variable in Python
"""



