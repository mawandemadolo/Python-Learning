student_dict = {
    "student": ["Mawande", "Netha", "Zizibele"],
    "scores": [56, 76, 98]
}

# # Loop through the dictionary
# for (key, value) in student_dict.items():
#     print(value)

# Loop through rows of a data frame
import pandas
student_data_frame = pandas.DataFrame(student_dict)
for (index, row) in student_data_frame.iterrows():
    print(row.student)
