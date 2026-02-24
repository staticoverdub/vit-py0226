# FUNCTION JUNCTION, whats your conjunction. 

def func_example():
    print("HEY GUYS I MADE A FUNCTION")
    
    
def fancy_function(phrase="You didn't input anything."):
    print(f"Hey, here's the phrase you wanted:{phrase}")
    
def fancy_adder(num1, num2):
    print(f"{num1} + {num2} = {num1+num2}")
    
def list_finder(name, list_of_students):
    if name in list_of_students:
        print(f"{name} is a student")
    else:
        print(f"No, {name} is not a student.")

       
func_example()

fancy_function()

fancy_adder(100, 200)

list_finder(input('Who are you looking for?'), ['Jenny', 'TJ', 'Alvin'])