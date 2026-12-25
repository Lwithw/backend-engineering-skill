# When do I need this?

Add a tool only when you have the problem it solves. Every extra service must be installed, secured, monitored and paid for. These ideas apply in any language.

## Start from the need

| I need to... | Pattern | Start simple | Add when needed |
|---|---|---|---|
| Answer a quick request | Request and response | Normal API call | - |
| Run slow work (email, PDF, images) | Background worker | Jobs table and a worker | Job library or message broker |
| Run work at a set time | Scheduled job | Cron or platform scheduler | Job library with scheduling |
| Hear from another service | Webhook | An endpoint that verifies and saves | Worker to process events |
| Show live updates from the server | Polling or Server-Sent Events | Polling | Server-Sent Events |
| Send messages both ways, live | WebSocket | - | Chat, live location, multiplayer |
| Read the same data very often | Cache | Better query and index | Redis or similar |
| Pass work between services | Message broker | A direct call | RabbitMQ, Kafka or a cloud queue |
| Work offline or get web push | Service worker (browser) | - | Web apps only |

## Background job tools

| Language | Common choices |
|---|---|
| Python | Celery, RQ |
| JavaScript / TypeScript | BullMQ |
| Go | Asynq, River |
| Java | Spring with a broker, Quartz for scheduling |
| C# / .NET | Hangfire |
| PHP | Laravel Queues |
| Ruby | Sidekiq |

These are examples. Prefer what the project already uses, and check current documentation.

## Redis

Use it for caching, sessions, shared rate limits and short-lived codes. Before caching, decide when data expires, how updates clear it and what happens if Redis is down. Do not make a cache the only copy of important data such as payments.

When a popular entry expires, many requests may rebuild it at once (a cache stampede). Let one rebuild it while others wait or use the old value, and vary expiry times.

## Easy to confuse

- A **service worker** runs in the browser. A **background worker** runs on the server.
- A **webhook** is one service calling another. A **WebSocket** is an open connection, usually between app and server.
- **Celery** runs jobs. It still needs a **broker**, such as RabbitMQ or Redis, to carry them.

## Before adding anything, answer

1. What problem have we actually seen or clearly expect?
2. What is the simplest solution without a new service?
3. What happens when the new service fails?
4. Who will run and monitor it?
