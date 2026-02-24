import math

# 1 data types (see canvas)

_name = "chris"
favorite_band = "not snow patrol"
favorite_dog = 'shiba inu'
favorite_decimal = 11.465
favorite_number = 8
favorite_bool = False

print(_name, type(_name))
print(favorite_decimal, type(favorite_decimal))
print(favorite_bool, type(favorite_bool))
print('\n\n')
# 4 Arithmetic Operators

a = 4
b = 5
c = 11.7

sum_result = a + b
print(sum_result, type(sum_result))

sub_result = a - b
print(sub_result, type(sub_result))

prod_result = a * b
print(prod_result, type(prod_result))

div_result = c / a
print(div_result, type(div_result))

mod_result = c % a #modulo gets you the remainder
print(mod_result, type(mod_result))

flr_result = c // a # floor does division, ALWAYS rounds down.
print(flr_result, type(flr_result))

mod_result = round(mod_result, 1) #this shoudl get us to the exact 3.7 we want/expect
print(mod_result, type(mod_result))

mod_ceil = math.ceil(mod_result)

print(mod_ceil) #here, mod_ceil == 4

mod_ceil += 6 # the same thing as mod_ceil = mod_ceil + 6

print(mod_ceil) #it's 10 here.

mod_ceil **= 2

print(mod_ceil) # should be 100

#errors below. oops!

# print(my_color) #NameError

name = "chris"

# name += 3 #This line gets you a TypeError


# CASTING!

age = int(input("What is your age: "))

age += 1

print(f"Your age next year will be {age}") #heck yeah f string!

name = input("What's your name? ")
print(f"oh no: {name * age}")



