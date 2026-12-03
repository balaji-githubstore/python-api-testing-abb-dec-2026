# create a repo
import requests
import json
from dacite import from_dict
from model.git_repo_module import RepoModel

json_token_file=r"D:\Mine\Company\ABB Dec 2026\AutomationProject\data\secret.json"
bearer_token="Bearer "+str(json.load(fp=open(json_token_file,"r"))["token"])


url = "https://api.github.com/repos/dbala-cloud/abb-api-2026"

payload = json.dumps({
  "description": "python pytest api automation123"
})
headers = {
  'Content-Type': 'application/json',
  'Authorization': bearer_token
}

response = requests.request("PATCH", url, headers=headers, data=payload)

print(response.status_code)

# covert repo dictionary to RepoModel
# schema validation using data model - RepoModel 
updated_repo_model=from_dict(data_class=RepoModel,data=response.json())

print(updated_repo_model.id)
print(updated_repo_model.name)
print(updated_repo_model.description)

assert  updated_repo_model.description=="python pytest api automation123"