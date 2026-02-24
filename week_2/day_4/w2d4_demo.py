#dictionaries!

pokemon_1 = {
    "name" : "Pikachu",
    "weight": 16,
    "level" : 20,
    "hp" : 75,
    "type" : 'electric',
    "height" : 24,
    "owner": "Ash",
    "next_evolution" : "Raichu"
}

pokemon_2 = {
    "name" : "Umbreon",
    "weight": 44,
    "level" : 17,
    "hp" : 82,
    "type" : "Dark",
    "height" : 36,
    "owner" : "Gary",
    "next_evolution" : None
}

pokemon = [pokemon_1, pokemon_2]

print(f"Your first Pokemon's info: {pokemon_1}")
print(f"The name of your second pokemon is: {pokemon_2['name']}")

print(f"{pokemon_1} weighs {pokemon_1['weight']} lbs.")

print(f"OH NO Spearows attacked {pokemon_1['name']}! He lost 2 pounds...")

pokemon_1['weight'] -= 2

print(f"{pokemon_1['name']} NOW weighs {pokemon_1['weight']} lbs.")

print(f"Keys: {pokemon_1.keys()}")
print(f"Values: {pokemon_1.values()}")
print(f"Items: {pokemon_1.items()}")

pokemon_1.update({'owner': "Team Rocket"})

print(f"Oh noooo, {pokemon_1['name']} was captured by {pokemon_1['owner']}!!")

def pokemon_printer(pokemon):
    for k, v in pokemon.items():
        print(f"This pokemon's {k} is {v}.")
        
        
pokemon_printer(pokemon_1)

pokemon_1.pop('next_evolution')
pokemon_1.popitem()
del pokemon_1['height']
pokemon_1.clear()
del pokemon_1
# print(pokemon_1) #this will error because it does not exist!