# Architecture

This is the first sketch (Phase 0). It will change as we build; every important change gets a line in [decisions.md](decisions.md).

## The big picture

Both apps talk only to one Python backend. The backend uses three AI and ML services and four data stores. A small Node.js service pushes real-time notifications.

```mermaid
flowchart TB
    web["Web app<br/>Next.js"]
    mobile["Mobile app<br/>Expo"]
    api["API service<br/>FastAPI (Python)"]
    notify["Notifications service<br/>Node.js, WebSockets"]
    ingest["Ingestion worker<br/>CVs, job ads, official guides"]
    rag["Matching and RAG<br/>CV-to-job match, cited visa answers"]
    model["Fit-scoring model<br/>tracked in MLflow"]
    pg[("PostgreSQL<br/>tables + pgvector")]
    redis[("Redis<br/>cache, job queue")]
    s3[("S3<br/>uploaded files")]
    llm["LLM API<br/>external"]

    web --> api
    mobile --> api
    notify -. push .-> web
    notify -. push .-> mobile
    api --> ingest
    api --> rag
    api --> model
    api --> redis
    redis --> notify
    ingest --> pg
    ingest --> s3
    rag --> pg
    rag --> llm
    model --> pg
```

## Components

| Component | Folder | What it does | Phase |
| --- | --- | --- | --- |
| Web app | `apps/web` | Pages for sign-up, CV upload, job matches, visa Q&A, tracker | 2 |
| Mobile app | `apps/mobile` | Alerts, reminders, saved jobs offline | 5 |
| API service | `services/api` | Login, all business logic, the only door to the data | 1 |
| Notifications service | `services/notifications` | Listens for events on Redis, pushes them to apps | 5 |
| Ingestion worker | `services/api` (background worker) | Turns PDFs and web pages into text, chunks, and embeddings | 3 |
| Matching and RAG | `services/api` | Ranks jobs, explains gaps, answers visa questions with citations | 3 |
| Fit-scoring model | `ml` | Trained model served behind the API | 4 |
| Data pipeline | `pipelines` | Nightly job-ad import, cleaning, de-duplication | 4 |
| Infrastructure | `infra` | AWS resources as Terraform code | 6 |

## Example: what happens when you ask a visa question

1. The web app sends `POST /questions` with your question and your login token.
2. The API checks the token, then checks the cache: was this exact question answered recently?
3. If not, it turns the question into an embedding and asks PostgreSQL (pgvector) for the 5 closest passages from official guides. This is a nearest-neighbour search over a graph index called HNSW.
4. It sends the question plus those passages to the LLM with instructions: answer only from these passages, cite them, say "I don't know" otherwise.
5. It checks the answer has at least one citation, stores it in the cache, and streams it back to the browser.

## First data model sketch

| Table | Main columns | Notes |
| --- | --- | --- |
| `users` | id, email, password_hash, created_at | Passwords are hashed, never stored as text |
| `cvs` | id, user_id, file_key, parsed_skills (JSON), embedding | `file_key` points to the PDF in S3 |
| `jobs` | id, source, external_id, title, company, location, description, embedding, posted_at | Unique on (source, external_id) to stop duplicates |
| `matches` | user_id, job_id, fit_score, reasons (JSON), created_at | Written by the model in Phase 4 |
| `applications` | id, user_id, job_id, status, deadline, notes | Status: saved, applied, interview, offer, rejected |
| `guide_chunks` | id, source_url, title, text, embedding, fetched_at | Official guide passages for RAG |

## Where computer science shows up

| Concept | Where in Landed |
| --- | --- |
| Hash maps | Answer cache keyed by a hash of the question; de-duplicating job ads |
| Heaps | Top-K best-fitting jobs |
| Graphs (HNSW) | Vector search in pgvector |
| Graphs (BFS) | Skills graph: what to learn next for a target job |
| B-trees | PostgreSQL indexes on `user_id`, `posted_at` |
| Queues | Background jobs for CV parsing and embeddings |
| Dynamic programming | Fuzzy matching of skill names ("Pytorch" to "PyTorch") |
| Geospatial search, Dijkstra | Map and commute times (stretch goal) |
