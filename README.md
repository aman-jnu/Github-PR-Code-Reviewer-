# Automated GitHub PR Code Reviewer (Local LLM)

This tool listens for GitHub Pull Request events via webhooks, analyzes the git diff using a local Ollama LLM, and posts a bug-focused code review comment back to the PR.

## Features
- **Local LLM:** Uses Ollama (Llama-3 or DeepSeek-Coder) for private and free code analysis.
- **Bug Hunter Focus:** Prompted to prioritize logic flaws and security vulnerabilities.
- **FastAPI:** High-performance backend with asynchronous webhook processing.
- **Modular Design:** Easy to extend with new LLM models or different review strategies.

## Setup Instructions

### 1. Install Ollama
Download and install Ollama from [ollama.com](https://ollama.com).
Pull the model you want to use:
```bash
ollama pull llama3
```

### 2. Environment Variables
Copy `.env.example` to `.env` and fill in your GitHub details:
- `GITHUB_TOKEN`: A Personal Access Token (classic) with `repo` scope.
- `GITHUB_WEBHOOK_SECRET`: A secret string you define (used to verify GitHub payloads).

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Server
```bash
uvicorn app.main:app --reload
```

### 5. Expose Locally for GitHub
Use `ngrok` or `cloudflared` to expose your local port 8000:
```bash
ngrok http 8000
```
Copy the forwarding URL (e.g., `https://random-id.ngrok-free.app`).

### 6. Configure GitHub Webhook
- Go to your GitHub Repository Settings -> Webhooks -> Add webhook.
- **Payload URL:** `https://your-ngrok-url.app/api/webhooks/github`
- **Content type:** `application/json`
- **Secret:** Use the same secret as in your `.env`.
- **Events:** Select "Let me select individual events" and check "Pull requests".

## Testing
- Open a Pull Request in the configured repository.
- Verify the FastAPI logs show "Review triggered".
- Wait for the AI to post a comment on your PR!
