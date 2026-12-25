# Security and privacy

Ask: what is valuable, who could abuse it, and where does untrusted data enter?

## Basics

- **Authentication** is who you are. **Authorisation** is what you may do. Check both on the server.
- Check access to the specific object: `/orders/42` must belong to this user.
- Give users, services and database accounts the least access they need.
- Hash passwords with a maintained algorithm such as Argon2id or bcrypt. Never write your own.
- Set expiry, rotation and revocation for sessions and tokens.
- Keep secrets out of Git. Rotate any that leak.
- Use TLS, secure cookie settings, request limits and rate limits.
- Limit upload type and size, and store files safely.
- Keep sensitive data out of logs, URLs and errors.
- Audit sensitive and admin actions.
- Run dependency, secret and static-analysis scans in CI.
- Follow current OWASP guidance.

## CSRF

If the browser sends login cookies automatically, another website can trick a logged-in user's browser into making a request.

- Use the framework's CSRF protection (anti-CSRF tokens).
- Set `SameSite` on cookies, as an extra layer.
- Never change data on a `GET` request.
- APIs that accept only a token in the `Authorization` header are generally not exposed to this.

## Multi-tenant apps

A tenant is one customer organisation sharing your system.

- Take the tenant from the logged-in identity, not from a value the client sends.
- Scope every query, job, export, cache key and file by tenant.
- Test that tenant A cannot read or change tenant B.

## Privacy

- Collect only what you need.
- Define who can access it, how long it is kept, and how it is exported, corrected and deleted.
- Remember backups, caches, logs and third parties.
- Use synthetic data outside production.
- Legal requirements depend on the country; get proper review.

## Cryptography and post-quantum readiness

- Use maintained libraries and protocols. Never invent cryptography.
- Keep an inventory of algorithms, certificates and keys, and keep them replaceable.
- Identify data that must stay secret for many years.
- NIST post-quantum standards include ML-KEM (FIPS 203), ML-DSA (FIPS 204) and SLH-DSA (FIPS 205). Check current support before adopting.
- Do not claim "quantum-safe" without evidence for the whole path.
