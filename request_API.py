import requests

response = requests.get('https://api.github.com/repos/python/cpython')

print(response.status_code)
print(response.json())

if response.status_code == 200:
    data = response.json()
    print("Request was successful.", data["name"])    
else:
    print("Request failed with status code:", response.status_code) 