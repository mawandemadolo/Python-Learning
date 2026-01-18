# You are going to write a List Comprehension to create a new list called squared_numbers.
# This new list should contain every number in the list numbers but each number should be squared.
# e.g: 4 * 4 = 16

numbers = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
squared_numbers = [num * num for num in numbers]
print(squared_numbers)

# In this list comprehension exercise you will practice using list comprehension
# to filter out the even numbers from a series of numbers.
# First, use list comprehension to convert the list_of_strings to a list of integers called numbers.
# Then use list comprehension again to create a new list called result.
# This new list should only contain the even numbers from the list numbers.

list_of_strings = ['9', '0', '32', '8', '2', '8', '64', '29', '42', '99']
numbers = [int(num) for num in list_of_strings]
result = [num for num in numbers if num%2==0]
print(numbers)

# Take a look inside file1.txt and file2.txt. They each contain a bunch of numbers, each number on a new line.
# You are going to create a list called result which contains the numbers that are common in both files.

with open("file1.txt", mode='r') as f1, open("file2.txt", mode='r') as f2:
    data1 = set(line.strip() for line in f1)
    data2 = set(line.strip() for line in f2)

result = [int(num) for num in data1 if num in data2]
print(result)
