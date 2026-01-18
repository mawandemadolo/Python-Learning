import pandas

# Print contents of CSV file using Pandas
data = pandas.read_csv("weather_data.csv")
print(data)

# Convert data to a dictionary
data_dict = data.to_dict()
print(data_dict)

# Determine the average temperature
average_temp = data["temp"].mean()
print(average_temp)

# Determine the maximum temperature
max_temp = data.temp.max()
print(max_temp)

# Print the row with the minimum temperature
min_temp = data.temp.min()
print(data[data.temp == min_temp])

# Determine the temperature in Thursday
thursday = data[data.day == "Thursday"]
print(thursday.condition)

# Convert Monday's temperature from Celsius to Fahrenheit
monday = data[data.day == "Monday"]
monday_temp = int(monday.temp)
monday_temp_F = monday_temp * 9/5 + 32
print(monday_temp_F)

# Create a dataframe from scratch
data_dict = {
    "students": ["Luke", "Mawande", "Josh"],
    "scores": [76, 56, 65]
}
data = pandas.DataFrame(data_dict)
data.to_csv("new_data.csv")