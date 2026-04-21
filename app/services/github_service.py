from github import Github
import httpx
from app.core.config import get_settings

settings = get_settings()

class GitHubService:
    def __init__(self, token: str):
        self.gh = Github(token)

    def get_pr_diff(self, repo_name: str, pr_number: int) -> str:
        """
        Fetches the raw diff of a Pull Request.
        """
        repo = self.gh.get_repo(repo_name)
        pr = repo.get_pull(pr_number)
        
        # We use httpx to fetch the raw diff from the URL provided by PyGithub
        # because PyGithub doesn't provide a clean method for raw diff.
        diff_url = pr.diff_url
        headers = {"Authorization": f"token {settings.GITHUB_TOKEN}"}
        
        with httpx.Client() as client:
            response = client.get(diff_url, headers=headers)
            response.raise_for_status()
            return response.text

    def post_pr_comment(self, repo_name: str, pr_number: int, comment: str):
        """
        Posts a Markdown comment on a Pull Request.
        """
        repo = self.gh.get_repo(repo_name)
        pr = repo.get_pull(pr_number)
        pr.create_issue_comment(comment)

github_service = GitHubService(settings.GITHUB_TOKEN)
