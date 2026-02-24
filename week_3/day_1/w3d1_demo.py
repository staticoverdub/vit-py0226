# lets do an openpyxl refresher and enumerate! 

import openpyxl
from openpyxl import Workbook

wb = Workbook()
ws = wb.active

# ^ There is your openpyxl starter code.

# now we talk about enumerate



chris = {
    'name' : 'Chris',
    'age' : 39, 
    'sleepy' : True
}

jael = {
    'name' : 'Jael',
    'age' : 22, 
    'sleepy' : False
}

steve = {
    'name' : 'Steve',
    'age' : 36, 
    'sleepy' : True
}



people = [chris, jael, steve]

for person in people:
    person['pets'] = []
    pet_in = input(f"hey {person['name']}! \n What's a pet you have? enter to exit: ")
    while pet_in:
        person['pets'].append(pet_in)
        pet_in = input(f"hey {person['name']}! \n What's a pet you have? enter to exit: ")
    else:
        pass

# for person in people: #first run, it will return 'Chris', second run = 'Jael'
#     print(person)
    
# print(f"Chris's pets are: {people[0]['pets']} WOW.")

headers = list(chris.keys()) #shortcut to getting headers from a dict

print(f"headers: {headers}")

for index, header in enumerate(headers):
    print(f"Index: {index} | Header: {header}")
    ws.cell(row=1, column=index+1, value=header)
    
for row_index, person in enumerate(people):
    for col_index, content in enumerate(person.values()):
        ws.cell(row=row_index+2, column=col_index+1, value=str(content))
    
wb.save("week_3/spreadsheets/w3d1_demoexcel.xlsx")
    
# for (index, person) in enumerate(people): #first run, it will return (0, 'Chris'), second run (1, 'Jael') 
#     print(f"at index {index}, there is {person}")
#     print(f"if this were populating a sheet, {person} would be put in col {index+1}")