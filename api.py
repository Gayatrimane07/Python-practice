import urllib.request
import json

url = "https://v2.jokeapi.dev/joke/Any?type=twopart"

response = urllib.request.urlopen(url)
data = json.loads(response.read())

print(data["setup"])
input("Punchline ke liye Enter dabao...")
print(data["delivery"])