#DAY 3, booleans, evaluation, if/elif/else, and lists!

# name = 'Yulonda'
# age = 39
# some_other_number = 40
# sleepy = True
# pets = ['dog', 'cat']

# print(f"Is my name Steve? {name == 'Steve'}")
# print(f"Is {name} older than {some_other_number}? {age > some_other_number}")

# print(f"Is {name} older than {some_other_number}, and sleepy? {((age > some_other_number) or sleepy)}")

# if name == 'Chris' or age >= 40 and 'dog':
#     print("hey boo, you're looking old today. good thing you have pets!")
# elif name == 'Clifton' and sleepy == True:
#     print("Hello there, sir. Time for bed!")
# elif not not not (name == 'Yulonda' and sleepy == True):
#     print("hey Yulonda, why are you so tired it's only 9:52!")

# else:
#     print("I don't know you.")

# name = input("What's your name? ")
# age = int(input(f"How old are you, {name}? "))

# if age > 100:
#     print('yikes')
# elif age >= 60:
#     print("you're somewhat old")
# elif age >= 40:
#     print("you're middle aged")
# elif age >= 21:
#     print('go crack open a cold one with the boys')
# else:
#     print("still have time to go!")

# LISSSSTTTTTTTTTTTTTTS

students = ['Jenny', 'Erin', 'Amanda', 'Kruti', 'Stephanie', 'Brian', 'Alvin']

other_students = students[:]

print(f"Students: {students}")
print(f"Other Students: {other_students}")

students[3] = 'Clifton'

print(f"Students: {students}")
print(f"Other Students: {other_students}")

# print(f"{students[-3:-1]}")

# print(f"The length of students is: {len(students)}")
# print(f"The first student is: {students[0]}")

# person = input("who do you want to check on? ")

# if person in students:
#     print(f"{person} is here!")
# else:
#     print(f"{person} isn't here today ;(")
