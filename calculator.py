def add (a , b) :
    """ Return the sum of a and b."""
    return a + b
def subtract (a , b) :
    """ Return the difference of a and b."""
    return a - b
def multiply (a , b) :
    """ Return the product of a and b."""
    return a * b
def divide (a , b ):
    """ Return the quotient of a and b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

# idk why this is here

def modulo (a , b ):
    """ Return the remainder of a divided by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a % b