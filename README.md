# LLM Evaluation & Red-Team Lab

A platform for evaluating and testing Large Language Model (LLM) applications. It helps developers measure response quality, run automated evaluations, and identify potential security vulnerabilities through red-team testing.

## Key Features

- **Dataset Management:** Create and manage evaluation datasets and test cases.
- **LLM Evaluation:** Run evaluation tests against an LLM provider.
- **Evaluation Metrics:** Measure exact-match scores and semantic similarity.
- **Evaluation History:** Store evaluation runs and individual case results in PostgreSQL.
- **Red-Team Testing:** Test LLM responses against adversarial prompts.
- **Result Tracking:** Track run status, completed cases, failed cases, latency, and token usage.
- **Dashboard:** View evaluation and red-team activity.



## Technology Stack

### Frontend
- Next.js
- React
- TypeScript
- Tailwind CSS

### Backend
- Python
- FastAPI
- SQLAlchemy
- Pydantic

### Database
- PostgreSQL
- Neon (PostgreSQL hosting)

### AI & Evaluation
- Google Gemini API
- Sentence Transformers (`all-MiniLM-L6-v2`)
- Exact Match Evaluation
- Semantic Similarity Evaluation

### Testing
- Pytest

## System Architecture

The application follows a frontend-backend architecture.

```text
                 User
                  |
                  v
          Next.js Frontend
                  |
             REST API
                  |
                  v
           FastAPI Backend
                  |
        +---------+----------+
        |                    |
        v                    v
  Evaluation Engine     Red-Team Engine
        |                    |
        v                    v
   Gemini Provider      Gemini Provider
        |                    |
        +---------+----------+
                  |
                  v
             PostgreSQL
                  |
                  v
       Evaluation & Red-Team
              Results
```

The frontend communicates with the FastAPI backend through REST API endpoints. The backend manages datasets, evaluation runs, red-team tests, and result persistence using PostgreSQL.



## Installation and Setup

### Prerequisites

Make sure you have installed:

- Python 3.12+
- Node.js and npm
- PostgreSQL database
- Git
- uv (Python package manager)

### 1. Clone the Repository

```bash
git clone https://github.com/harshithkumarT/llm-evaluation-redteam-lab.git

cd llm-evaluation-redteam-lab
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd server
```

Create and activate a virtual environment:

```bash
uv venv
source .venv/bin/activate
```

Install dependencies:

```bash
uv pip install -r requirements.txt
```

Create your environment file:

```bash
cp .env.example .env
```

Open `server/.env` and configure the required values:

```env
DATABASE_URL=your_postgresql_connection_string
GEMINI_API_KEY=your_gemini_api_key
```

Start the FastAPI server:

```bash
python -m uvicorn app.main:app --reload
```

Backend API: `http://127.0.0.1:8000`

API documentation: `http://127.0.0.1:8000/docs`

### 3. Frontend Setup

Open another terminal and navigate to the frontend directory:

```bash
cd client
```

Install dependencies:

```bash
npm ci
```

Create `client/.env.local` with:

```env
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000/api/v1
```

Start the frontend:

```bash
npm run dev
```

Frontend: `http://localhost:3000`

### 4. Verify the Application

Check the following backend endpoints:

- `GET /health` — Backend health check.
- `GET /health/db` — Database connectivity check.
- `/docs` — Interactive API documentation.

Open `http://localhost:3000` to access the frontend.

**Important:** Never commit `.env` or `.env.local` files. Keep API keys and database credentials private.

## API Endpoints

The backend exposes REST API endpoints through FastAPI.

Base URL:

```text
http://127.0.0.1:8000/api/v1
```

### Dataset Management

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/datasets/` | List datasets |
| POST | `/datasets/` | Create a dataset |
| GET | `/datasets/{dataset_id}/test-cases/` | List test cases |
| POST | `/datasets/{dataset_id}/test-cases/` | Create a test case |

### Evaluation

Evaluation endpoints allow users to start evaluation runs and retrieve their results.

### Red-Team Testing

Red-team endpoints allow users to execute adversarial test suites and inspect the results.

### Health Checks

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Check backend health |
| GET | `/health/db` | Check database connectivity |

For the complete endpoint list, request schemas, and response examples, visit:

`http://127.0.0.1:8000/docs`

## Evaluation Workflow

1. Create an evaluation dataset.
2. Add test cases containing questions and reference answers.
3. Select the dataset and start an evaluation run.
4. The backend sends each test case to the configured LLM provider.
5. The evaluation engine calculates exact-match and semantic-similarity scores.
6. Generated responses, scores, latency, and token usage are stored in PostgreSQL.
7. Review the evaluation run and individual case results.

## Red-Team Workflow

1. Start a red-team test run.
2. Execute the adversarial test cases against the configured LLM provider.
3. Analyze the model's responses.
4. Record passed, failed, and inconclusive results.
5. Review the red-team run history and results.

## Testing

The backend test suite uses Pytest.

Run the tests from the `server` directory:

```bash
python -m pytest -q
```

### Latest Test Results

- **34 tests passed**
- **0 tests failed**
- **12 warnings**

The warnings are non-blocking Pytest collection warnings related to application classes and router objects.

## Current Limitations

- Evaluation currently uses Google Gemini as the LLM provider.
- Exact match and semantic similarity are basic evaluation metrics.
- Semantic similarity does not guarantee factual correctness.
- Red-team results may include inconclusive outcomes that require manual review.
- The application is an MVP and is not intended for production-scale workloads.

## Future Improvements

Potential improvements for future versions include:

- Support for multiple LLM providers.
- LLM-as-a-Judge evaluation.
- Advanced hallucination and faithfulness detection.
- RAG retrieval evaluation metrics.
- Improved red-team attack coverage.
- User authentication and role-based access control.
- Background task processing for larger evaluation workloads.
- Production deployment, monitoring, and observability.

## Project Status

The 10-day MVP includes dataset management, LLM evaluation, semantic similarity scoring, red-team testing, PostgreSQL persistence, and a web-based interface.

The project is currently focused on end-to-end verification, documentation, and final improvements.