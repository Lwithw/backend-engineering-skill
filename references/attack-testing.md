# Attack your own work

After building a feature, stop being its author and try to break it.

## Limits

- Only code and systems the user owns or is authorised to test.
- Run attacks locally or in an isolated test environment with fake data. Never against production or third-party services.
- No destructive or load-heavy tests without explicit approval.

## Steps

1. List what is worth stealing or abusing (money, accounts, personal data, admin actions).
2. List every place input enters (requests, headers, files, webhooks, queue messages).
3. Try the attacks below that apply.
4. For each success, write a failing test, fix the cause, and run the test again.
5. Check for the same mistake elsewhere.

## What to try

| Attack | Try | Should happen |
|---|---|---|
| Other people's data | Change the ID to another user's or tenant's | Refused |
| Privilege | Call an admin action as a normal user; send `role` or `is_admin` | Refused or ignored |
| Login | No token, expired token, altered token, token after logout | Refused |
| Guessing | Repeated password or one-time code attempts | Limited |
| Injection | Quotes and query or shell syntax in every input | Treated as plain data |
| Script injection | HTML or script in stored text | Escaped when shown |
| Tampering | Change price, amount or status; send negative or huge values | Server rejects or recalculates |
| Replay | Repeat a payment, coupon or webhook | No second effect |
| Race | Send many identical or competing requests together | Rules still hold |
| Workflow | Skip or reorder steps, such as confirm before pay | Refused |
| Files | Wrong type, oversized, `../` in the name | Rejected |
| URL fetching | Give internal or metadata addresses | Blocked |
| Leaks | Trigger errors; read responses and logs | No secrets or internals |
| CSRF | Submit a state-changing request from another site using the login cookie | Refused |
| Forged webhook | Missing or wrong signature | Rejected |

## Report

For each attempt: what was tried, the result (blocked, broken, not tested), the fix and its test.

Passing these does not prove the system is secure. High-risk systems still need review by a security professional.
