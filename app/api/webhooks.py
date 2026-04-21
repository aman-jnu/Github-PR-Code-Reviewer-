import hmac
import hashlib
from fastapi import APIRouter, Request, Header, HTTPException, BackgroundTasks
from app.core.config import get_settings
from app.services.github_service import github_service
from app.services.llm_service import get_code_review

from app.models.github_payloads import GitHubPRPayload

router = APIRouter()
settings = get_settings()

def verify_signature(payload: bytes, signature: str):
    if not signature:
        return False
    sha_name, signature = signature.split('=')
    if sha_name != 'sha256':
        return False
    mac = hmac.new(settings.GITHUB_WEBHOOK_SECRET.encode(), msg=payload, digestmod=hashlib.sha256)
    return hmac.compare_digest(mac.hexdigest(), signature)

async def run_review_workflow(repo_name: str, pr_number: int):
    try:
        diff = github_service.get_pr_diff(repo_name, pr_number)
        review = await get_code_review(diff)
        github_service.post_pr_comment(repo_name, pr_number, f"### AI Code Review (Bug Hunter)\n\n{review}")
    except Exception as e:
        print(f"Error in review workflow: {e}")

@router.post("/github")
async def github_webhook(
    request: Request,
    background_tasks: BackgroundTasks,
    x_hub_signature_256: str = Header(None)
):
    payload_body = await request.body()
    
    if not verify_signature(payload_body, x_hub_signature_256):
        raise HTTPException(status_code=401, detail="Invalid signature")

    # FastAPI handles JSON parsing and validation via Pydantic
    try:
        data = GitHubPRPayload.model_validate_json(payload_body)
    except Exception:
        # If it's not a PR event we recognize, we just ignore it
        return {"status": "Event ignored (unsupported schema)"}
    
    if data.action in ["opened", "synchronize"]:
        background_tasks.add_task(run_review_workflow, data.repository.full_name, data.pull_request.number)
        return {"status": "Review triggered"}

    return {"status": f"Event ignored (action: {data.action})"}
