def convert_fluid_ounces(fluid_ounces):

    fluid_ounces = float(fluid_ounces)
    liters = fluid_ounces * 0.029574
    pints = fluid_ounces * 0.0625
    quarts = fluid_ounces * 0.03125

    print(f"\n{fluid_ounces} fluid ounces is equivalent to {liters} liters, {pints} pints or {quarts} quarts.")


def convert_liters(liters):

    liters = float(liters)
    fluid_ounces = liters * 33.814
    pints = liters * 2.11338
    quarts = liters * 1.05669

    print(f"\n{liters} liters is equivalent to {fluid_ounces} fluid ounces, {pints} pints or {quarts} quarts.")


def convert_pints(pints):

    pints = float(pints)
    fluid_ounces = pints * 16
    liters = pints * 0.473176
    quarts = pints * 0.5

    print(f"\n{pints} pints is equivalent to {liters} liters, {fluid_ounces} fluid ounces or {quarts} quarts.")


def convert_quarts(quarts):

    quarts = float(quarts)
    fluid_ounces = quarts * 32
    liters = quarts * 0.946353
    quarts = quarts * 0.5

    print(f"\n{quarts} quarts is equivalent to {liters} liters, {fluid_ounces} fluid ounces or {quarts} quarts.")


if __name__ == "__main__":

    liquid_weight=input("Enter the unit of liquid weight to be converted (Ounces, Liters, Pints or Quarts): ").lower()
    value = float(input(f"\nEnter a value in {liquid_weight} to convert: "))

    if liquid_weight == "quarts":
        convert_quarts(value)

    elif liquid_weight == "pints":
        convert_pints(value)

    elif liquid_weight == "ounces":
        convert_fluid_ounces(value)

    elif liquid_weight == "liters":
        convert_liters(value)

    else:
        print("\n\nOops, something went wrong. Please contact the Administrator.")