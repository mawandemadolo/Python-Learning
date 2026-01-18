city_name = ["Mthatha", "Durban", "Polokwane", "Cape Town", "Johannesburg"]
population = [10000, 20000, 30000, 40000, 50000]
province = ["EC", "KZN", "LP", "WC", "GP"]

city_tuples = list(zip(city_name, population, province))

class City:

    def __init__(self, city_name, population, province):
        self.city_name = city_name
        self.population = population
        self.province = province

    def __str__(self):
        return f"{self.city_name} {self.population} {self.province}"

cities = []
for city_info in city_tuples:
    city_name, population, province = city_info

    # Calling and printing an instance of the City class
    city_instance = City(city_name, population, province)
    print(city_instance)

# Example using list comprehension
cities = [City(city_name, population, province) for city_name, population, province in city_tuples]
print(cities)
