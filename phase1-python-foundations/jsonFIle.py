# JSON stands for JavaScript Object Notation.

# JSON is commonly used for:
# - Storing structured information.
# - Saving application settings.
# - Working with APIs.
# - Transferring data between applications.

import json as js

pokemon = {
    'name' : 'bulbazur',
    'type' : "grass",
    'size' : 1.0
}

# Writing json
#with open('pokemonCharmander.json', 'a') as file:
#    js.dump(pokemon, file, indent=4)

# json.dump() writes Python data into a JSON file
# ident=4 makes json more readable


# Reading json file

with open('pokemonCharmander.json', 'r') as file:
    pkmon = js.load(file)

# js.load() read its content

print(pkmon['name'])
print(pkmon['type'])
print(pkmon['size'])











