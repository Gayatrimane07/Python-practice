import urllib.request
import json

url = "https://api.adviceslip.com/advice"

response = urllib.request.urlopen(url)
data = json.loads(response.read())

print(data["slip"]["advice"])