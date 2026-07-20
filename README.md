# Gymelite Chatbot Microservice

A multi-intent chatbot service built with **Python, FastAPI, Celery, and MongoDB**. This microservice classifies user queries and resolves them through three distinct paths:

1. **Generic (Greetings)**: Uses friendly conversational responses.
2. **Analytics (Business Reports)**: Parses query parameters, calls internal aggregation functions scoping tenant owner boundaries, and generates conversational metrics.
3. **Knowledge Base (How-to Guide)**: Computes local Cosine Similarity vectors to match relevant system documentation and refines step-by-step instructions.

It also features a background data pipeline to clean, embed, and ingest Q&A documentation updates, alongside an embedded **HTML/JS Admin Portal**.

---

## Technical Stack
- **Framework**: FastAPI (Async)
- **Background Worker**: Celery + Redis
- **Database**: MongoDB (motor async driver / PyMongo) — Fully supports both local MongoDB (`mongodb://`) and MongoDB Atlas (`mongodb+srv://`) cloud clusters with TLS/SSL.
- **Embeddings**: SentenceTransformers `all-MiniLM-L6-v2` (Local, completely free)
- **Vector Search**: Custom in-memory NumPy Cosine Similarity over local MongoDB vectors
- **LLM API**: Configurable OpenAI-compatible client (Defaults to **Groq** using `llama-3.3-70b-versatile`)

---

## Quick Start (Docker Compose)

The easiest way to run the application, celery worker, Redis, and MongoDB together is using Docker Compose:

### 1. Configure Environments
Copy the template `.env.example` into `.env`:
```bash
cp .env.example .env
```
Open `.env` and fill in your details (especially `LLM_API_KEY` for Groq/OpenAI, and `JWT_SECRET_KEY` for decoding user tokens).

### 2. Launch Services
Run the docker container services:
```bash
docker-compose up --build -d
```
This starts:
- **FastAPI API Server**: `http://localhost:8000`
- **Admin KB Portal**: `http://localhost:8000/admin/`
- **Celery Background Worker** (runs pipeline jobs)
- **Celery Flower Dashboard**: `http://localhost:5555` (monitor task workers)
- **MongoDB Database**: `mongodb://localhost:27017`
- **Redis Cache/Broker**: `redis://localhost:6379/0`

---

## Knowledge Base Initial Seeding & Embedding

Once the containers are running:
1. Navigate to the **Admin KB Portal**: `http://localhost:8000/admin/`
2. Click the **"Seed Gymelite Docs"** button. This automatically seeds the database with the pre-parsed Q&A documentation matching the entire 117 pages of Gymelite features.
3. Click the **"Trigger Pipeline"** button. This dispatches the Celery worker task which:
   - Loads the records.
   - Cleans and normalizes formatting.
   - Generates vector embeddings using the local transformer model.
   - Saves them back into MongoDB.
4. Your chatbot is now ready to answer any operational or how-to queries about the system!

---

## API Documentation

FastAPI interactive swagger docs are available at `http://localhost:8000/docs`.

### 1. POST `/api/v1/chat`
Main conversation endpoint. Requires Authorization bearer JWT from Gymelite.

**Request Payload**:
```json
{
  "query": "How do I add a new member in the gym?",
  "session_id": "optional-uuid-here"
}
```

**Response Payload**:
```json
{
  "session_id": "session-uuid",
  "gym_owner_id": "gym-owner-id-from-jwt",
  "intent": "knowledge_base",
  "response": "To register a new member in Gymelite, go to the Members page, click the 'Member Onboarding' button in the top right corner, and fill in the details...",
  "timestamp": "2026-07-19T00:00:00Z",
  "metadata": {
    "intent": "knowledge_base"
  }
}
```

### 2. GET `/api/v1/history/sessions`
Lists all previous chat sessions belonging to the logged-in gym owner.

### 3. GET `/api/v1/history/sessions/{session_id}`
Returns full message history for a specific session.

---

## Local Native Development (macOS Tip)

If you are running the microservice natively on macOS (outside of Docker) with Homebrew MongoDB/Redis:

1. **Start FastAPI API Server:**
   ```bash
   PYTHONPATH=. uvicorn app.main:app --reload
   ```

2. **Start Celery Worker (Important for macOS Apple Silicon):**
   When running natively on macOS, PyTorch (used by `sentence-transformers`) initializes Apple Metal GPU contexts (`MPSGraphObject`). The macOS Objective-C runtime prevents carrying GPU contexts across process forks and will crash standard Celery workers with a `SIGABRT` error, locking database records in `processing` state.
   
   To avoid this, run Celery using the **`solo` pool mode** (which executes tasks inline in a single process without forking):
   ```bash
   celery -A app.pipeline.celery_app worker --loglevel=info --pool=solo
   ```

3. **Start Celery Flower (Optional monitoring):**
   ```bash
   celery -A app.pipeline.celery_app flower --port=5555
   ```