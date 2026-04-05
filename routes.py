from fastapi import APIRouter
from app.github_service import get_repos, create_issue, list_issues

router = APIRouter()

# Fetch repositories
@router.get("/repos/{username}")
def fetch_repos(username: str):
    return get_repos(username)

# Create issue
@router.post("/create-issue")
def create_issue_api(owner: str, repo: str, title: str, body: str):
    return create_issue(owner, repo, title, body)

# List issues
@router.get("/list-issues")
def list_issues_api(owner: str, repo: str):
    return list_issues(owner, repo)