# Function that adds 5 to input
def add_five(x): return x + 5

# Function that multiplies input by 2
def multiply_by_two(x): return x * 2

# Higher-order function that composes two functions
# Returns a new function that applies f2 first, then f1
def compose(f1, f2):
    return lambda x: f1(f2(x))

# Create composed function: add_five(multiply_by_two(x))
my_func = compose(add_five, multiply_by_two)

# Call with 5: multiply_by_two(5) = 10, then add_five(10) = 15
print(my_func(5))  # Output: 15
