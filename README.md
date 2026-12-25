# Backend Engineering Skill

**A free skill that guides your AI coding agent to structure, test and attack-test backends.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

## What is it?

A set of instructions and short guides your AI agent reads while doing backend work: planning, APIs, databases, testing, security and deployment. It explains decisions in beginner-friendly language.

## What problem does it solve?

Getting an API to respond is only the start. Beginners, and AI agents, can miss what happens when a request is sent twice, two users act at once, or someone changes an ID to read another person's data. This skill asks the agent to check for these and to report what it did not verify.

## Which AI agents can use it?

It uses the `SKILL.md` format, so agents that support Agent Skills can load it, including Claude Code. The installer also supports tools such as Cline, GitHub Copilot, Gemini CLI and OpenCode. Behaviour may differ between agents.

## How is it different from language-specific skills?

It focuses on engineering decisions that apply in Go, Node.js, Python, Java or any other stack, and follows your project's existing conventions. A language or framework skill is still useful for idioms and APIs, and you can use both.

## Install

Run this inside your project (needs [Node.js](https://nodejs.org)):

```bash
npx skills add Lwithw/backend-engineering-skill
```

Using only Claude Code? This creates just the `.claude/skills` folder:

```bash
npx skills add Lwithw/backend-engineering-skill -a claude-code --copy
```

Add `-g` to install it for all your projects.

Without Node.js, clone it for Claude Code:

```bash
git clone https://github.com/Lwithw/backend-engineering-skill.git ~/.claude/skills/backend-engineering
```

Then try:

> Help me structure a backend for a library management app.

> Add a payment endpoint, then try to break it.

## What it covers

| Area | Guide |
|---|---|
| Folder structure and architecture | [structure.md](references/structure.md) |
| When to use Redis, queues, workers, webhooks, WebSockets | [when-to-use.md](references/when-to-use.md) |
| API design | [api.md](references/api.md) |
| Database, transactions, idempotency, migrations | [database.md](references/database.md) |
| Login and permissions | [auth.md](references/auth.md) |
| File uploads | [files.md](references/files.md) |
| Testing | [testing.md](references/testing.md) |
| Security and privacy | [security.md](references/security.md) |
| Debugging and production incidents | [debugging.md](references/debugging.md) |
| Attacking your own work | [attack-testing.md](references/attack-testing.md) |
| Reliability, performance, deployment | [operations.md](references/operations.md) |
| Review checklists | [checklists.md](references/checklists.md) |

## How it works

Discover → Specify → Design → Build → Verify → Attack → Review → Report

The effort scales with the task: a small fix stays small, while risky changes get a plan first. The main rules are in [SKILL.md](SKILL.md).

## Example

[`examples/payments`](examples/payments) shows ports and adapters with idempotent payment recording (Python 3.9+, no dependencies):

```bash
cd examples/payments
python -m unittest -v
```

## Contributing

Issues and pull requests are welcome. Keep additions short, practical and language-neutral.

## License

[MIT](LICENSE)
