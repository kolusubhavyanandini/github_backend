# app/github_service.py
import requests
from app.config import GITHUB_TOKEN

# Fetch repositories for a user
def get_repos(username):
    url = f"https://api.github.com/users/{username}/repos"
    headers = {"Authorization": f"Bearer {GITHUB_TOKEN}"}
    response = requests.get(url, headers=headers)
    return response.json()

# Create an issue in a repo
def create_issue(owner, repo, title, body):
    url = f"https://api.github.com/repos/{owner}/{repo}/issues"
    headers = {"Authorization": f"Bearer {GITHUB_TOKEN}"}
    data = {"title": title, "body": body}
    response = requests.post(url, headers=headers, json=data)
    return response.json()

# List issues from a repo
def list_issues(owner, repo):
    url = f"https://api.github.com/repos/{owner}/{repo}/issues"
    headers = {"Authorization": f"Bearer {GITHUB_TOKEN}"}
    response = requests.get(url, headers=headers)
    return response.json()