int_list = [
    92, 18, 75, 4, 61, 33, 88, 27, 50, 11, 79, 45, 99, 6, 22,
    57, 1, 83, 38, 70, 15, 96, 49, 7, 64, 29, 81, 53,100, 3,
    72, 41, 95, 20, 68, 35, 8, 59, 13, 86, 47, 91, 2, 77, 24
    ]

long_list_of_strings = [
    "apple", "banana", "cherry", "date", "elderberry", "fig", "grape",
    "honeydew", "kiwi", "lemon", "mango", "nectarine", "orange", "papaya",
    "quince", "raspberry", "strawberry", "tangerine", "ugli fruit",
    "vanilla", "watermelon", "xigua", "yellow passion fruit", "zucchini",
    "apricot", "blackberry", "cantaloupe", "dragon fruit", "eggplant",
    "feijoa", "guava", "huckleberry", "indian fig", "juniper berry",
    "kumquat", "lime", "mulberry", "nutmeg", "olive", "persimmon",
    "rambutan", "satsuma", "tomato", "uva ursi", "victoria plum",
    "white sapote", "ximenia", "yuzu", "ziziphus", "acai", "bilberry",
    "cloudberry", "dewberry", "empress plum", "finger lime", "gooseberry",
    "hawthorn", "ice cream bean", "jaboticaba", "karkalla", "lingonberry",
    "marionberry", "nance", "oregon grape", "pineberry", "redcurrant",
    "salal berry", "tayberry", "ugni", "voavanga", "wax apple",
    "xoconostle", "yangmei", "zabricot"
]

my_even_numbers = [num for num in int_list if num%2==0]
print(my_even_numbers)

short_strings = [string for string in long_list_of_strings if len(string) <= 5]
print(short_strings)

short_lengths = [len(string) for string in long_list_of_strings if len(string) <= 5]
print(short_lengths)


