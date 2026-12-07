# Decision log

Every important technical choice gets one row: what we chose, what else we considered, and why. Newest first. This is how real teams remember why things are the way they are (often called architecture decision records, or ADRs).

| # | Date | Decision | Alternatives considered | Why |
| --- | --- | --- | --- | --- |
| 5 | 2026-12-07 | AWS as the cloud | Google Cloud, Azure | Most common cloud in AI engineer job ads; free tier covers early phases |
| 4 | 2026-12-07 | React Native with Expo for mobile | Flutter, native Swift and Kotlin | Shares TypeScript and React skills with the web app |
| 3 | 2026-12-07 | Python (FastAPI) for the main API, Node.js only for notifications | All Python, all Node.js | Python is the language of AI jobs; a small Node.js service shows both backend languages without doubling the work |
| 2 | 2026-12-07 | PostgreSQL with pgvector for both app data and embeddings | A separate vector database (Qdrant, Pinecone) | One database to run and back up; pgvector is fast enough at our scale |
| 1 | 2026-12-07 | One repository (monorepo) for all apps and services | One repository per app | Easier to review changes that touch several parts; one place for recruiters to look |
