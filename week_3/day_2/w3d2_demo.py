# YEAH YEAH REQUESTS! 

"""
API docs:
{
  "characters": "https://rickandmortyapi.com/api/character",
  "locations": "https://rickandmortyapi.com/api/location",
  "episodes": "https://rickandmortyapi.com/api/episode"
}

"""

import requests, json

url = 'https://rickandmortyapi.com/api/character'

response = requests.get(url)

print(response)

response_data = response.json()

print(response_data['info'])
print(f'There are {response_data['info']['count']} entries in the character API')



for i in range(20):
    print(f"the {i}th one belongs to {response_data['results'][i]['name']}!")