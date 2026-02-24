# modules and how to import and use them! YAY

import math

import pyttsx3

# import random
import person_picker
from person_picker import picker

print(f"Person picker has these functions: {dir(person_picker)}")

# num = math.sqrt(674)

# print(f"sqrt of something = {num}")

# print(f"Random number:{random.randint(0, 100)}")

students = ['Jenny', 'Kevin', 'Tyler', 'Jael']

print(picker(students))

fruits = ['apples', 'bananas','kiwis','blackberries']

print(picker(fruits))


engine = pyttsx3.init()
# engine.say(f"{picker(students)} REALLY LOVES TO EAT {picker(fruits)}")

engine.say("Damione, you need to type pip install pyttsx3")
engine.runAndWait()
# print(f"{picker(students)} REALLY LOVES TO EAT {picker(fruits)}")