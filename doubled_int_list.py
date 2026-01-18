# Function that takes one list as input and returns
# a copy of the original list with its elements doubled.
# Use manual accumulation (i.e., not map or a list comprehension).
# Call this function `doubler`

nums = [4, 11, 6, 8, 23]

def doubler(input_list):
    doubled_list = []
    for value in input_list:
        doubled_value = value * 2
        doubled_list.append(doubled_value)
    return doubled_list


# Function called `num_doubled`, which takes one integer
# as input and returns this value, but doubled.

def num_doubled(num):
    return num * 2


# Use the built-in map function and `num_doubled`,
# write  a function `doubler_with_map` that does what
# `doubler` does, but using `map` and `num_doubled`

def doubler_with_map(list_nums):
    return list(map(num_doubled, list_nums))


# Make a function `doubler_with_map_and_lambda`
# that does the same thing using an anonymous
# function rather than `num_doubled`.

def doubler_with_map_and_lambda(list_nums):
    return list(map(lambda num: num * 2, nums))


# Finally, the provided assert statements to test and find bugs

assert doubler(nums) == [8, 22, 12, 16, 46]
assert num_doubled(3) == 6
assert list(doubler_with_map(nums)) == [8, 22, 12, 16, 46]
