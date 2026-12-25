---
name: backend-engineering
description: Guides planning, structuring, building, testing, securing, migrating and reviewing backend systems in any language or framework, with beginner-friendly explanations. Use when creating or changing APIs, services, workers, database schemas, integrations or backend architecture, or when someone asks how to structure or test a backend.
---

# Backend Engineering

Build the smallest correct system that protects its business rules, data and users, and stays easy to change. Adapt to the project's language, framework and conventions.

## Rules

1. Understand the existing system before changing it.
2. Ask when unclear, especially about money, permissions, data ownership, deletion and public APIs.
3. Make the smallest complete change. Build one thin end-to-end slice at a time.
4. Never say a command or test passed unless you ran it and read the result.
5. Never hide failures, weaken a test to make it pass, or change unrelated code.
6. Get explicit approval before destructive actions, production migrations, data deletion, secret rotation or infrastructure changes.
7. Do not commit, push, merge or rewrite Git history unless asked.
8. Project instructions (`AGENTS.md`, `CONTRIBUTING.md`, architecture docs) override this skill. Say so when they conflict.

## When the user is a beginner

- Explain the reason for each decision in one or two plain sentences.
- Define a term the first time you use it.
- Recommend one option and say when another would be better.
- Show a small example before a general rule.

## Match the effort to the task

| Task | Do |
|---|---|
| Small (typo, one field, small bug) | Read the related code, fix, run the tests, report in a few lines |
| Medium (endpoint, job, schema change) | Short plan, build, test, review the diff |
| Large or risky (new module, money, auth, data migration) | Written plan with decisions and risks, then build the requested scope in slices; ask about anything material that is unclear |
| Destructive or affects production | Get explicit approval before acting |

## Workflow

1. **Discover.** Read the docs, folder tree, entry points, tests, migrations, CI and `git status`. Search for existing code before adding more. Note tests that already fail.
2. **Specify.** Goal, non-goals, users, business rules, states, permissions, acceptance criteria. For new systems or large features, ask about size: users, peak requests, data growth, and acceptable downtime and data loss. If unknown, state an assumption and design simply.
3. **Design.** Where the code goes, API and data changes, what happens on failure, how it will be tested.
4. **Build.** One slice at a time, with tests.
5. **Verify.** Run tests, lint, type checks and build. Report each separately; one passing says nothing about another. Mark any not run.
6. **Attack.** For anything that takes input or protects data or money, try to break what you built using `references/attack-testing.md`. Fix what breaks and keep the attack as a test.
7. **Review.** Read the diff using `references/checklists.md`.
8. **Report.** What changed, commands run and their results, what was not verified, remaining risks.

If the request is only to investigate or explain, do not edit files.

## Core ideas to keep in mind

- **Business rules live in one place,** not in controllers, ORM hooks or the frontend.
- **Validate input at the edge** and protect critical rules again where data changes.
- **Requests get repeated.** Make anything that charges, creates or sends safe to retry.
- **Two requests can arrive together.** Enforce rules with constraints, locks or atomic updates, not only a read-then-write check.
- **Everything external fails.** Set timeouts, limit retries, and have a way to recover.
- **The server decides permissions.** Check who the user is and whether they may touch this object.
- **Never store money as floating point.**

## Read the guide you need

| Working on | Read |
|---|---|
| Folders, layers, monolith, hexagonal, modules | `references/structure.md` |
| Whether to use a cache, queue, worker, webhook or WebSocket | `references/when-to-use.md` |
| APIs, errors, validation | `references/api.md` |
| Login, sessions, tokens, roles | `references/auth.md` |
| File uploads and storage | `references/files.md` |
| Schema, transactions, idempotency, migrations | `references/database.md` |
| What and how to test | `references/testing.md` |
| Auth, secrets, tenants, privacy, cryptography | `references/security.md` |
| Queues, webhooks, performance, logs, deployment | `references/operations.md` |
| A bug or a production problem | `references/debugging.md` |
| Trying to break your own work | `references/attack-testing.md` |
| Reviewing and finishing | `references/checklists.md` |

A runnable example of ports and adapters with idempotency is in `examples/payments/`.
