def skip_integers(*args):

    """
    Skips integers from various number of arguments and returns
    a list containing all other data types, except for integers.

    Args:
        *args: Various number of arguments of any data type allowed.

    Returns:
        list: A list containing all arguments that are not integers.
    """

    for value in args:
        if type(value) is not int:
            print(value)
        continue

data_list = skip_integers(3, 5.2, "value", 6.0, 4)

