import json
userProfilesString = '{"profiles": \n{"Iman"\n\n: {"tweets": 450, "likes": 2500, "followers": 190, "following": 300},\n\n"Allan"\n\n: {"tweets": 200, "likes": 700, "followers": 150, "following": 100},\n\n"Xinyan"\n\n: {"tweets": 1135, "likes": 3000, "followers": 400, "following": 230},\n\n"Hao"\n\n: {"tweets": 645, "likes": 800, "followers": 300, "following": 500},\n"Harman"\n\n: {"tweets": 300, "likes": 1750, "followers": 200, "following": 400}}}'

data = json.loads(userProfilesString)

data["profiles"]["Iman"]["tweets"] += 5
data["profiles"]["Iman"]["likes"] += 5
data["profiles"]["Allan"]["tweets"] += 1
data["profiles"]["Xinyan"]["tweets"] += 10
data["profiles"]["Xinyan"]["following"] += 17
data["profiles"]["Xinyan"]["followers"] += 25

json_data=json.dumps(data)
json_data_sorted=json.dumps(data, sort_keys=True, indent=4)

print(json_data_sorted)

