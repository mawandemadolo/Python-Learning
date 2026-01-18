def convert_kg(kg_value):
    """
    Convert a given value in kilograms to its equivalent in pounds and ounces.

    Args:
        kg_value (int or float or str): The value in kilograms to be converted.
                                        It will be cast to a float internally.

    Returns:
        None: This function prints the conversion results directly and does
              not return any value.
    """

    kg = float(kg_value)
    ounces = kg * 35.274
    pounds = kg * 2.20462

    print(f"\n{kg} kilograms is equivalent to {ounces} ounces or {pounds} pounds.")


def convert_pounds(pounds_value):
    """
    Convert a given value in pounds to its equivalent in kilograms and ounces.

    Args:
        pounds_value (int or float or str): The value in pounds to be converted.
                                             It will be cast to a float internally.

    Returns:
        None: This function prints the conversion results directly and does
              not return any value.
    """

    pounds = float(pounds_value)
    kg = pounds * 0.453592
    ounces = pounds * 16

    print(f"\n{pounds} pounds is equivalent to {kg} kilograms or {ounces} ounces.")



def convert_ounces(ounces_value):
    """
    Convert a given value in ounces to its equivalent in kilograms and pounds.

    Args:
        ounces_value (int or float or str): The value in ounces to be converted.
                                             It will be cast to a float internally.

    Returns:
        None: This function prints the conversion results directly and does
              not return any value.
    """

    ounces = float(ounces_value)
    kg = ounces * 0.0283
    pounds = ounces * 0.0625

    print(f"\n{ounces} ounces is equivalent to {kg} kilograms or {pounds} pounds.")


if __name__ == "__main__":

    # Accept unit of weight as input.
    unit_of_weight=input("Enter the unit of weight to be converted (Kilograms, Pounds or Ounces): ").lower()

    # Assert expected unit of weights types.
    possible_unit_of_weight = ["kilograms", "pounds", "ounces"]
    assert unit_of_weight in possible_unit_of_weight, "\n\nUnexpected input! Please use a correct unit of weight."

    # Input unit of weight to be converted.
    value = float(input(f"\nEnter a value in {unit_of_weight} to convert: "))

    # Call the expected function based on unit of weight.
    if unit_of_weight == "kilograms":
        convert_kg(value)

    elif unit_of_weight == "pounds":
        convert_pounds(value)

    elif unit_of_weight == "ounces":
        convert_ounces(value)

    else:
        print("\n\nOops, something went wrong. Please contact the Administrator.")