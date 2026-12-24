# APIs

## For every endpoint, decide

- Method and resource name, e.g. `POST /orders`, `GET /orders/{id}`
- Request and response fields
- Who may call it, and on which objects
- Success and error status codes
- What happens if it is sent twice

## Status codes beginners need

| Code | Meaning |
|---|---|
| 200 / 201 / 204 | OK / created / done with no body |
| 400 or 422 | Invalid input |
| 401 | Not logged in |
| 403 | Logged in but not allowed |
| 404 | Not found (or hidden from this user) |
| 409 | Conflict with current state |
| 429 | Too many requests |
| 500 | Our fault |

## One error shape everywhere

```json
{"error": {"code": "ORDER_ALREADY_PAID", "message": "This order is already paid."}}
```

Never send stack traces, SQL, secrets or internal hostnames to clients.

## Safety and compatibility

- Validate types, lengths, ranges, formats and allowed values.
- Reject unexpected fields where a client could set something it should not, such as `role` or `price`.
- Allowlist sort and filter fields.
- Paginate lists and cap the page size.
- Limit body size and set timeouts.
- Rate limit login, one-time code, search and other costly or abusable endpoints.
- Configure CORS narrowly. CORS is not authentication.
- Do not break existing clients. Version or deprecate deliberately.
- Document each endpoint with an example request and its errors.
