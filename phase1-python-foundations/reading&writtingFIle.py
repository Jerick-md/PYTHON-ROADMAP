#This is an important Python topic because it teaches you how to save data, read existing data, and handle errors without crashing your program.

# Mode	Meaning
# r	    Read an existing file
# w	    Write to a file (overwrites existing content)
# a	    Append new content
# x	    Create a new file; error if it exists



files = open('data.txt', 'a')
files.write('\nHello Kaina Catiliano')
files.close()

#There a better way to do this using with statement

with open('data.txt', 'r') as file:
    content = file.readlines()
    print(content)

# Code	              What it does
# print(file)	      Displays the file object
# file.read()	      Reads the entire file
# file.readline()	  Reads one line
# file.readlines()	  Reads all lines into a list
# file.close()	      Closes the file


