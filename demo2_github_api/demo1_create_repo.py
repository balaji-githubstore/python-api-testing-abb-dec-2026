# create a repo
import requests
import json

json_token_file=r"D:\Mine\Company\ABB Dec 2026\AutomationProject\data\secret.json"
bearer_token="Bearer "+str(json.load(fp=open(json_token_file,"r"))["token"])

url = "https://api.github.com/user/repos"

payload = json.dumps({
  "name": "abb-api-2026",
  "description": "api testing and automation project",
  "private": True
})
headers = {
  'Accept': 'application/vnd.github+json',
  'Content-Type': 'application/json',
  'Authorization': bearer_token
}

response = requests.request("POST", url, headers=headers, data=payload)
print(response.status_code)
print(response.json())
print(response.json()["message"])
# get message inside error key and print it

