import requests
import json
import requests_cache

req = requests.get("https://api.datamuse.com/words", params={"rel_rhy":"funny"})
r_cache = requests_cache.get("https://api.datamuse.com/words", params={"rel_rhy":"funny"})

my_json = req.json()
my_text = req.text
my_url = req.url

print(f"Request URL: {my_url}\n"
      f"Text: {my_text}\n"
      f"JSON: {my_json}\n")
