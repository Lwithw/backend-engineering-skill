# Checklists

## Review

- [ ] Meets the acceptance criteria, nothing unrelated changed
- [ ] Code sits in the right module or layer
- [ ] Input validated; errors safe and consistent
- [ ] Permissions checked per object and tenant
- [ ] Safe under retries and concurrent requests
- [ ] Transaction boundaries correct; no external calls inside
- [ ] Migration versioned, tested, compatible
- [ ] Tests cover failures, not only success
- [ ] Attack testing done; results and untested items reported
- [ ] No secrets or personal data in logs
- [ ] Docs and setup steps updated

## Common mistakes

- Business logic in route handlers
- Read-then-write checks with no constraint
- Floating-point money
- Permission checks only in the frontend
- Editing an old migration
- Lists with no pagination
- Retrying a payment without an idempotency key
- Mock-only tests for database behaviour
- Microservices or many interfaces before they are needed

## Report

```text
TASK:
WHAT CHANGED (files):
DATA / API CHANGES:
UNIT TESTS:
INTEGRATION / CONTRACT / E2E TESTS:
LINT AND TYPE CHECKS:
BUILD:
SECURITY CHECKS:
(for each: command and result, or "not run")
NOT TESTED OR NOT VERIFIED:
RISKS AND NEXT STEPS:
```
