# An example for args

def add(*args):
    sum = 0
    for n in args:
        sum += n
    return sum
print(add(1, 2, 3, 4, 5, 6, 7, 8, 9, 10))


# An example for **kwargs with positional argument n

def calculate(n, **kwargs):
    n += kwargs["add"]
    print(n)
    n *= kwargs["multiply"]
    print(n)
calculate(1, add=3, multiply=4)

