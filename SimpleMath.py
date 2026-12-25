# source/SimpleMath.py

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    return x / y if y != 0 else None

def modulus(x, y):
    return x % y if y != 0 else None

def power(x, y):
    """Return x ** y, or None if it is undefined, not real, or overflows a float.

    Integer results are exact and have no size limit, so very large exponents can be slow.
    """
    if x == 0 and y < 0:
        return None
    try:
        result = x ** y
    except OverflowError:
        return None
    # A negative base with a fractional exponent gives a complex number.
    return None if isinstance(result, complex) else result

if __name__ == "__main__":
    x = 10
    y = 2

    print("Addition Value is:")
    print(add(x, y))

    print("Subtraction Value is:")
    print(subtract(x, y))

    print("Multiplication Value is:")
    print(multiply(x, y))

    print("Division Value is:")
    print(divide(x, y))

    print("Modulus Value is:")
    print(modulus(x, y))

    print("Power Value is:")
    print(power(x, y))
