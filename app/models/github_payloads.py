from pydantic import BaseModel
from typing import Optional

class Repository(BaseModel):
    full_name: str

class PullRequest(BaseModel):
    number: int
    diff_url: str

class GitHubPRPayload(BaseModel):
    action: str
    pull_request: PullRequest
    repository: Repository
