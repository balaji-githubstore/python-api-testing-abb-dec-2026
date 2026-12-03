import requests
import json
from dacite import from_dict
from model.git_repo_module import RepoModel
json_token_file = r"D:\Mine\Company\ABB Dec 2026\AutomationProject\data\secret.json"
bearer_token = "Bearer "+str(json.load(fp=open(json_token_file, "r"))["token"])


url = "https://api.github.com/user/repos"

payload = ""
headers = {
    'Accept': 'application/vnd.github+json',
    'Authorization': bearer_token
}

response = requests.request("GET", url, headers=headers, data=payload)

print(response.json()[0])


# repo_model=from_dict(data_class=RepoModel,data=response.json()[0])
# print(repo_model.id)
# print(repo_model.name)
# covert list of repo dictionary to list[RepoModel]
repos = [from_dict(data_class=RepoModel, data=repo) for repo in response.json()]
print(repos)
print(repos[0])
# print(repo_model.id)
# print(repo_model.name)

for repo in repos:
    print(repo.id)
    print(repo.description)
    print(repo.owner.email)
    print(repo.owner.url)