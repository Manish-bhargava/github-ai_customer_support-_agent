# AI Customer Support Agent

Layered AI copilot for support agents: FastAPI backend, Streamlit dashboard, Groq LLM, RAG (ChromaDB), and Mem0 memory.

## Deploy on Render

This repo includes a [Render Blueprint](https://render.com/docs/blueprint-spec) (`render.yaml`) that creates two services:

| Service | Purpose |
|---------|---------|
| `customer-support-api` | FastAPI backend (`main.py`) |
| `customer-support-dashboard` | Streamlit UI (`app.py`) |

### Step 1 — Push to GitHub

```bash
git init
git add .
git commit -m "Prepare for Render deployment"
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

### Step 2 — Create services on Render

1. Go to [dashboard.render.com](https://dashboard.render.com)
2. Click **New** → **Blueprint**
3. Connect your GitHub repo
4. Render reads `render.yaml` and shows both services — click **Apply**

### Step 3 — Set environment variables

On the **customer-support-api** service, open **Environment** and add:

| Variable | Required | Description |
|----------|----------|-------------|
| `GROQ_API_KEY` | Yes | Groq API key for the LLM |
| `GOOGLE_API_KEY` | Recommended | Gemini embeddings for RAG (falls back to local embeddings without it) |

The dashboard service gets `API_BASE_URL` automatically from the API service.

### Step 4 — Ingest the knowledge base

After the API is live, index the bundled docs once:

```bash
curl -X POST "https://YOUR-API-URL.onrender.com/api/knowledge/ingest" \
  -H "Content-Type: application/json" \
  -d '{"clear_existing": false}'
```

Replace `YOUR-API-URL` with your Render API URL (e.g. `customer-support-api.onrender.com`).

### Step 5 — Open the dashboard

Visit the **customer-support-dashboard** URL from your Render dashboard.

---

## Local development

```bash
# Install dependencies
pip install uv
uv sync

# Copy and fill in API keys
cp .env.example .env   # create .env with GROQ_API_KEY, GOOGLE_API_KEY

# Terminal 1 — API
uv run python main.py

# Terminal 2 — Dashboard
API_BASE_URL=http://localhost:8000 uv run streamlit run app.py
```

## Project structure

```
main.py              → FastAPI entry point
app.py               → Streamlit dashboard
customer_support_agent/
  api/               → Routes and app factory
  services/          → Copilot orchestration, drafts, knowledge
  integrations/      → RAG, Mem0 memory, support tools
  repositories/      → SQLite data layer
  core/              → Settings
knowledge_base/      → Markdown docs for RAG
```

## Notes for Render free tier

- Services spin down after ~15 minutes of inactivity; first request may take 30–60 seconds.
- SQLite and ChromaDB data live on ephemeral disk and reset on redeploy. For persistence, upgrade to a paid plan and add a [persistent disk](https://render.com/docs/disks) mounted at `/app/data` on the API service.
