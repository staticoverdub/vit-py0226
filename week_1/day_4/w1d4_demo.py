students = ['Jenny', 'Erin', 'Amanda', 'Kruti', 'Stephanie', 'Brian', 'Alvin']
# more_students = ['Victor', 'Moses', 'Sashaine']

# print(f"Students List, original: {students}")

# students.insert(1, 'Reggie') # put reggie at index 1

# print(f"Students List A: {students}")

# if 'Chris' in students:
#     students.remove('Chris') #remove Chris from ANYWHERE if he is on the list.

# print(f"Students List B: {students}")

# students.pop(2) 

# print(f"Students List C: {students}")

# popped = students.pop() 

# print(f"Students List D: {students}")
# print(f"popped student: {popped}")

# del students[0]

# print(f"Students List E: {students}")

# students.clear()

# print(f"Students List F: {students}")

# del students

# print(f"Students List G: {students}")

students = ['Jenny', 'Erin', 'Amanda', 'Kruti', 'Stephanie', 'Brian', 'Alvin']

for student in students:
    print(f"Hey {student} how's class?")
else:
    print("all done!")
    
winner = 'Chris'
incrementor = 0

while winner != 'Stephanie':
    winner = students[incrementor]
    print(f"Student: {students[incrementor]}")
    incrementor += 1
    
print(f"we're out of the loop, winner is: {winner}")
    
    
print(type(range(3)))

for number in range(6, 100, 8):
    print(number)