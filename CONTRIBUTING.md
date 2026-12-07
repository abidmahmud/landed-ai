# How we work

Landed is built like a small professional team: Claude writes most of the code, and Abid leads, reviews every change, and writes some parts on their own.

## Workflow

1. Every piece of work starts as a GitHub issue.
2. Work happens on a branch named after it, for example `phase-1/auth`.
3. Changes arrive as a pull request (PR) that explains what changed and why.
4. Abid reviews the PR: reads the code, asks questions in comments, then approves or asks for changes.
5. Only reviewed PRs are merged into `main`. `main` should always work.

## Commit messages

Short summary line in the imperative ("Add login endpoint", not "Added login"), then a blank line and the reason if it is not obvious.

## Review checklist

- Do I understand what this change does and why?
- Are there tests for the new behaviour?
- Are secrets kept out of the code (in `.env`, never committed)?
- Is anything named confusingly?
- Would I be able to explain this code in an interview?

## Local setup

You need [Git](https://git-scm.com/) and [Docker Desktop](https://www.docker.com/products/docker-desktop/).

```bash
git clone https://github.com/abidmahmud/landed-ai.git
cd landed-ai
cp .env.example .env      # then change the password in .env
docker compose up -d      # starts PostgreSQL (with pgvector) and Redis
docker compose ps         # both should show "healthy" after a few seconds
```

Python and Node.js setup instructions arrive with Phases 1 and 2.
