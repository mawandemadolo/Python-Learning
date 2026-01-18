import requests
import json

baseurl = 'https://api.chucknorris.io/jokes/random'
response = requests.get(baseurl, params={'firstName': 'Mawande', 'lastName': 'Madolo'})
outputs = json.loads(response.text)
outputs['firstName'] = 'Mawande'
outputs['lastName'] = 'Madolo'
print(json.dumps(outputs, indent=4))
