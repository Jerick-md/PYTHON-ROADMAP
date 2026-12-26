#A module in Python is a file containing reusable Python code, such as functions, variables, and classes. 
# You can import it into your program instead of writing everything from scratch.

#Some useful module numpy, scikit-learn, matplotlib, seaborn, scipy, os, tkinter, random, time, etc..

# when importing a module we use ' import moduleName as alias '
#Example:
import os # we did not use alias cuz its shorter module name

#import nummpy as np # np its alias

# Sometimes we want to access a certain function in module we use 'from'
#Example:
from sklearn import LinearRegression 

# Remember Some Module isn't installed in our local device so we need to install it to be able to use it using
# "pip" on terminal
#Example: (on terminal)
# python -m pip install python-docx