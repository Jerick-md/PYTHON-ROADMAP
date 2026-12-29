# Handling error in our code is very crucial, let your work became smoothly
# using try, except and finally 

# ask using for a number to divide
try: 
    Num1 = int(input('Enter a number: '))
    Num2 = int(input('Enter a number: '))
    
    result = Num1 / Num2
    print('Quotient:', result)
    
except ZeroDivisionError:
    print('Invalid Input!') # show when you try ti div 0 by itself.
    
finally:
    print('This always Run') # run even its error
