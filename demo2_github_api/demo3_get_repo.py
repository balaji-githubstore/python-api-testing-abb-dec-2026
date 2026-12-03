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

# covert list of repo dictionary to list[RepoModel]
# does schema validation
repos = [from_dict(data_class=RepoModel, data=repo) for repo in response.json()]

# fetch id, description, owner's email, owner's url from each Repomodel object 
for repo in repos:
    print(repo.id)
    print(repo.description)
    print(repo.owner.email)
    print(repo.owner.url)