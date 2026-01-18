country_codes = ['usa', 'esp', 'chn', 'jpn', 'mex', 'can', 'rus', 'rsa', 'jam']


#############################################################################


def ends_in_n(country_code):
    """
    Finds country codes that end with character 'n'.
    """
    return country_code.endswith('n')

ends_in_n_filter = list(filter(ends_in_n, country_codes))
print(ends_in_n_filter)


#############################################################################


def transform_uppercase(some_string):
    """
    Transforms all country codes to uppercase using map transformer function.
    """
    return some_string.upper()

using_map_to_upper = list(map(transform_uppercase, country_codes))
print(using_map_to_upper)


#############################################################################


"""
Lambda function to transform country codes to uppercase
"""
using_lambda_to_upper = list(map(lambda st: st.upper(), country_codes))
print(using_lambda_to_upper)
