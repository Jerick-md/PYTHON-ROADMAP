# Dictionary is another collection of data, but unlike other collection like List, Tuple, Set,
#    dictionary use Key-Value-pairs, meaning it has a two info in one value and it use {} like set

#Example

person_info = {
    'name':'Dave',
    'age': 22,
    'course': 'BSCS',
    'year': '3rd',
    'block': '1'
}

print(person_info)       #output: {'name': 'Dave', 'age': 22, 'course': 'BSCS', 'year': '3rd', 'block': '1'}
print(type(person_info)) #output: <class 'dict'>

#Dictionary Methods
    # x.keys()           -> return keys of a dic
    # x.values()         -> return value of a dic 
    # x.items()          -> return all key-value-pairs
    # x.pop()            -> removes a specific key and returns its value.
    # x.popitem()        -> remove last inserted key-value-pairs and return
    # x.get()            -> get the value by key
    # x.update({})       -> adds new entries or updates existing entries
    # x.clear()          -> remove key-values-pairs
    # x.copy()           -> copy a dic
    # x.setdefault()     -> returns the value of a key. If the key doesn't exist, it inserts the key with a default value. 
    # x.fromkey()        -> creates a new dictionary using an iterable of keys and a shared default value
    
#Practice
print(person_info.keys())   #output: dict_keys(['name', 'age', 'course', 'year', 'block'])
print(person_info.values()) #output: dict_values(['Dave', 22, 'BSCS', '3rd', '1'])
print(person_info.items())  #output: dict_items([('name', 'Dave'), ('age', 22), ('course', 'BSCS'), ('year', '3rd'), ('block', '1')])

#You can use for loops
for keys,values in person_info.items():
    print(f'{keys} : {values}')
    
print(person_info.pop('name'))    #output: Dave
print(person_info.popitem())      #output: ('block', '1')
print(person_info.get('age'))     #output: 22

person_info.update({'Name': 'Calamdag', 'status': 'In relationship'}) 
print(person_info)                #output: {'age': 22, 'course': 'BSCS', 'year': '3rd', 'Name': 'Calamdag', 'status': 'In relationship'}

newresult = person_info.setdefault('remarks', 'Pass')
print(newresult)                 #output: Pass
print(person_info)               #output: {'age': 22, 'course': 'BSCS', 'year': '3rd', 'Name': 'Calamdag', 'status': 'In relationship', 'remarks': 'Pass'}


newdic = dict.fromkeys(keys, 'SorsuSTudent')
print(newdic)                    #output: {'b': 'SorsuSTudent', 'l': 'SorsuSTudent', 'o': 'SorsuSTudent', 'c': 'SorsuSTudent', 'k': 'SorsuSTudent'}