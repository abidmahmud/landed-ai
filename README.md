# Landed

**From student visa to job offer: an AI copilot for international talent in Germany.**

Landed helps international students and graduates in Germany with the two things that decide whether they can stay: finding a job that fits, and getting the paperwork right.

- **Job matching:** upload your CV, and Landed scores job ads against it and explains your skill gap in plain language.
- **Visa and paperwork answers:** ask about the job-seeker permit, the EU Blue Card, or city registration, and get answers cited to official pages.
- **Application tracking:** save jobs, track applications, and get deadline reminders on web and mobile.

> **Status:** Phase 0 (foundations). Nothing runs yet. Follow the roadmap below.

## Planned stack

| Layer | Technology |
| --- | --- |
| Web app | Next.js, TypeScript |
| Mobile app | React Native (Expo) |
| Main backend | Python, FastAPI |
| Notifications service | Node.js, TypeScript, WebSockets |
| Data | PostgreSQL with pgvector, Redis, S3 |
| AI | LLM API, embeddings, RAG with citations, evaluation suite |
| ML | scikit-learn, PyTorch, MLflow |
| Pipelines | Prefect |
| Cloud and DevOps | Docker, GitHub Actions, AWS, Terraform |

## Roadmap (26 weeks)

| Phase | Weeks | Outcome |
| --- | --- | --- |
| 0. Foundations | 1 | Repo, product brief, architecture, local setup |
| 1. Backend core | 2 to 4 | FastAPI, auth, PostgreSQL, tests, first live deploy |
| 2. Web app | 5 to 7 | Sign up, upload a CV, save job ads |
| 3. AI core | 8 to 12 | CV-to-job matching, cited visa answers, eval set in CI |
| 4. Own ML model | 13 to 16 | Fit-scoring model, MLflow, nightly data pipeline |
| 5. Mobile and notifications | 17 to 20 | Expo app, Node.js alert service |
| 6. Cloud and security | 21 to 24 | AWS with Terraform, CD, security hardening |
| 7. Showcase | 25 to 26 | Demo, design doc, write-ups |

## Documentation

- [Product brief](docs/product-brief.md): the problem, users, user stories, and success measures
- [Architecture](docs/architecture.md): how the parts fit together, with a diagram
- [Decision log](docs/decisions.md): what we chose and why
- [How we work](CONTRIBUTING.md): workflow, review checklist, local setup

## Repository layout

```
apps/web                 Next.js web app (Phase 2)
apps/mobile              Expo mobile app (Phase 5)
services/api             FastAPI backend (Phase 1)
services/notifications   Node.js notifications service (Phase 5)
ml                       Model training (Phase 4)
pipelines                Data pipelines (Phase 4)
infra                    Terraform for AWS (Phase 6)
docs                     Product, architecture, decisions, learning log
```

## Disclaimer

Landed gives general information, not legal advice. Always check official sources for visa and residence questions.

## License

[MIT](LICENSE)
