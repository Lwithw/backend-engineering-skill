# Login and permissions

Use the framework's authentication or a trusted provider before writing your own.

## Sessions or tokens

| | Server sessions | JWT access tokens |
|---|---|---|
| How | Client holds a random ID; server stores the session | Client holds signed data the server verifies |
| Logout | Easy: delete the session | Harder: valid until expiry unless you keep a revocation list |
| Good start for | Most web apps | APIs where several services must verify identity |

When unsure, use sessions.

## Tokens

- Keep access tokens short-lived.
- Store refresh tokens hashed, replace them on each use, and revoke the family if an old one is reused.
- Verify signature, expected algorithm, expiry, issuer and audience.
- A JWT is readable by anyone holding it. Put no secrets in it.
- In browsers, prefer `HttpOnly`, `Secure`, `SameSite` cookies over local storage. In mobile apps, use the platform's secure storage.

## Password reset and one-time codes

- Random, single use, short expiry, stored hashed.
- Limit attempts and resends, per account and per source.
- Give the same response whether or not the account exists.
- After a password change, end other sessions.

## Extra protection

- Offer multi-factor authentication (MFA), especially for admins. Provide single-use recovery codes, stored hashed, and a verified process for a lost device.
- Issue a new session ID after login, to prevent session fixation.
- API keys: show once, store hashed, limit their access, set expiry, and allow revoking and rotating.
- Test permission rules, including what must be refused.

## Signing in with another provider

- **OAuth 2.0** grants an app limited access to something. **OpenID Connect** adds identity, and is what "Sign in with Google" should use.
- Use a maintained library, the authorization code flow with PKCE, and validate `state`, `nonce` and redirect URLs.

## Service to service

- Give each service its own identity and only the access it needs, using short-lived tokens or mutual TLS.
- Do not trust a request just because it comes from the internal network.

## Permissions

- **Role based:** users have roles (`admin`, `staff`, `customer`); roles grant actions.
- **Ownership:** also check the object belongs to this user or tenant. A role alone is not enough.
- Deny by default, and keep the checks in one consistent place.
