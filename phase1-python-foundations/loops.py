#In python, loops are used to execute a block of code repeatedly as long as a certain condition is met. The most common types of loops in Python are `for` loops and `while` loops.
#Example: You want to print the numbers from 1 to 5. You can use a `for` loop to achieve this.

#THERE ARE TWO TYPES OF LOOPS IN PYTHON: for loops and while loops.

#while LOOPS
i = 1
while i >= 5: #check if i is less than or equal to 5 then execute the block of code inside the loop 
    newVal = i + 1 #increment the value of i by 1 in each iteration of the loop
    
    if newVal >= 5: #check if the new value of i is greater than 5 then break the loop
        break #breaks the loop if the condition is met
    else:
        continue #continues the loop if the condition is not met
    
#for LOOPS
for i in range(1,6): #range(1,6) generates numbers from 1 to 5 (6 is not included) because the range function generates numbers up to, but not including, the stop value. The loop will iterate over each number in this range.
    print(i) #prints the value of i in each iteration of the loop 
    
#Nested loops are loops inside another loop. They are used when you need to perform a series of operations for each item in a collection, and for each of those items, you need to perform another series of operations.
#Example: You want to print a multiplication table for numbers 1 to 3. You can use nested loops to achieve this.
for i in range(1, 4): #outer loop iterates over numbers 1
    for j in range(1, 4): #inner loop iterates over numbers 1
        print(f"{i} x {j} = {i*j}") #prints the multiplication of i and j in each iteration of the inner loop