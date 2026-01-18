import json
import requests

itunes_parameters = {
    "term": "Taylor Swift",
    "entity": "song"
}

itunes_base_url = "https://itunes.apple.com/search"
itunes_response = requests.get(itunes_base_url, params=itunes_parameters)
itunes_data = itunes_response.json()
print(json.dumps(itunes_data, indent=4))
