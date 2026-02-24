# ITP Week 3 Day 1 Practice

# import your required modules/methods
import openpyxl #imports the openpyxl module
from openpyxl import Workbook 

wb = Workbook() #creates a workbook 
# Let's access our default sheet:
ws = wb.active
ws.title = "Pokemon"

# given the following items, using the methods we covered, write to openpyxl

# use an external counter with just a for loop (no function)
clefairy = {
    "id": 35,
    "name": "clefairy",
    "base_experience": 113,
    "height": 6,
    "order": 56,
    "weight": 75,
}

headers = []
for key in clefairy.keys():
    headers.append(key)
    
counter = 1

for header in headers:
    ws.cell(row=1, column=counter, value=header)
    counter += 1   
    
values = []
for value in clefairy.values():
    values.append(value)
 

counter = 1   
for value in values:
    ws.cell(row=2, column=counter, value=value)
    counter += 1  
    
# print(headers)


# create a function that takes in a pokemon
weedle = {
    "id": 13,
    "name": "weedle",
    "base_experience": 39,
    "height": 3,
    "order": 17,
    "weight": 32
}

def poke_populator(pokemon):
    row_num = 3
    
    values = []
    for value in pokemon.values():
        values.append(value)
 
    counter = 1   
    for value in values:
        ws.cell(row=3, column=counter, value=value)
        counter += 1 

# call the function with weedle!

poke_populator(weedle)


wb.save('week_3/spreadsheets/w3d1practice.xlsx')