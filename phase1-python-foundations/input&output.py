#Python has a way to get data from the user using the input() function:
name = input("What is your name? ")
print(f"Hello, {name}!")

#And also you can use the input() function to get data from the user and store it in a variable:
age = input("What is your age? ")   
print(f"You are {age} years old.")
print(type(age)) #Output: <class 'str'>, because the input() function always returns a string.

#You can also use the int() function to convert the input to an integer:
age = int(input("What is your age? "))
print(f"You are {age} years old.")
print(type(age)) #Output: <class 'int'>, because we converted the input to an integer using the int() function.

#You can also use the float() function to convert the input to a floating-point number:
height = float(input("What is your height in meters? "))
print(f"You are {height} meters tall.")
print(type(height)) #Output: <class 'float'>, because we converted the input to a floating-point number using the float() function.