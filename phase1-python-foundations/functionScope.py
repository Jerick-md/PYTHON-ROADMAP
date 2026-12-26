# Using global keyword we can access to the variable that outside of a function

year = 2026

def merryChristmass():
    NextYear = 2027 # variable inside a function
    global year # global variable we can reassign new data
    year = 2028
    
    print(NextYear)
    print(year)
    
merryChristmass()

