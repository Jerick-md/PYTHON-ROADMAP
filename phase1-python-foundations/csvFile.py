# CSV means Comma-Separated Values.
#It's commonly used for storing tabular data, especially in Data Science.

import csv

pokemon = [
    ['name', 'type', 'size'],
    ['charmander', 'fire', 1.0],
    ['squirtle', 'water', 1.0],
    ['bulbazur', 'grass', 1.0]
]

# Writing Files
#with open('pokemonStarter.csv', 'w', newline='') as file:
 #   content = csv.writer(file) 
  #  content.writerows(pokemon)

#Reading Files 

#with open('pokemonStarter.csv', 'r') as file:
#    content = csv.reader(file)
    
#    for rows in content:
#        print(rows)

#Using DictReader()

with open('pokemonStarter.csv', 'r', newline='') as file:
    content = csv.DictReader(file)
    
    for rows in content:
        print(f'{rows['name']} : {rows['type']} : {rows['size']}')