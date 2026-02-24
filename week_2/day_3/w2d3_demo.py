# returns and modules! NEATO. 

# Create a function called subtract_num:

# Inside your function define two variables: x and y
# RETURN the difference of x and y

def subtract_num(x, y):
    return x - y

def weird_multiplier(first, second):
    return subtract_num(first, second) * second
    
subtract_num(6, 4)

print(weird_multiplier(10, subtract_num(6, 4)))
