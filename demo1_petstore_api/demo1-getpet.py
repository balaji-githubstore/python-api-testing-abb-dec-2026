import requests

response=requests.get("https://petstore.swagger.io/v2/pet/988")

print(response.status_code)
print(response.text)

print(response.json())

print(response.json()["id"])
print(response.json()["name"])
print(response.json()["status"])
print(response.json()["category"])
print(response.json()["category"]["id"])
print(response.json()["category"]["name"])

print(response.json()["photoUrls"])
print(response.json()["photoUrls"][0])
print(len(response.json()["photoUrls"]))

# get first id and name from tags
print(response.json()["tags"])
print(response.json()["tags"][0])
print(response.json()["tags"][0]["id"])
print(response.json()["tags"][0]["name"])

print(response.json()["tags"][1])
print(response.json()["tags"][1]["id"])
print(response.json()["tags"][1]["name"])