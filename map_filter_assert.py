# A  function called snames that takes one list of strings as input and
# returns a copy of it, that includes only the strings that start with S.
# Do manual accumulation; don't use filter or a list comprehension.

def snames(string_list):
    s_names = []
    for string in string_list:
        if string.upper().startswith('S'):
            s_names.append(string)
    return s_names

old_list = ['Sally', 'Sam', 'Bob', 'Anteater', 'Sven']


# Write a function called `sname` that takes one string as
# input and returns `True` if the string starts with `S`.

def sname(string):
    return string.upper().startswith('S')


# Define a function `snames_with_filter_and_sname`
# that does the same thing as `snames`
# but uses `filter` and `sname`.

def snames_with_filter_and_sname(string_list):
    return list(filter(sname, string_list))


# Define a function `snames_with_filter_and_lambda`
# that does same thing but with an anonymous function.

def snames_with_filter_and_lambda(string_list):
    return list(filter(lambda st: st.upper().startswith('S'), string_list))


# Using assert test cases to ensure that the functions return
# expected behavior when executed with various input.

names = ["Jack", "Samantha", "Nelson", "Swathi", "Shu-fen"]
lastnames = ["Vikander", "Anderson", "Tyler", "Anand" ,"Li"]

assert snames(names) == ['Samantha', 'Swathi', 'Shu-fen']
assert snames_with_filter_and_sname(names) == ['Samantha', 'Swathi', 'Shu-fen']
assert snames_with_filter_and_lambda(names) == ['Samantha', 'Swathi', 'Shu-fen']
assert snames(lastnames) == []
assert snames_with_filter_and_sname(lastnames) == []
assert snames_with_filter_and_lambda(lastnames) == []
