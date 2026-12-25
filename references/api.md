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

For invalid input, pick `400` or `422` using the project or framework convention and apply it the same way everywhere.

## One error shape everywhere

```json
{"error": {"code": "ORDER_ALREADY_PAID", "message": "This order is already paid."}}
```

For invalid input, add details per field:

```json
{"error": {"code": "VALIDATION_FAILED", "message": "Check the highlighted fields.",
  "fields": [{"field": "quantity", "message": "Must be at least 1."}]}}
```

Use the same shape for permission, conflict and unexpected errors.

Never send stack traces, SQL, secrets or internal hostnames to clients.

## Safety and compatibility

- Validate types, lengths, ranges, formats and allowed values.
- Reject unexpected fields where a client could set something it should not, such as `role` or `price`.
- Allowlist sort and filter fields.
- Paginate lists and cap the page size (see Pagination).
- Limit body size and set timeouts.
- Rate limit login, one-time code, search and other costly or abusable endpoints.
- Configure CORS narrowly. CORS is not authentication.
- Document each endpoint with an example request and its errors.

## API documentation

- Describe HTTP APIs with **OpenAPI**, the standard format.
- **Swagger UI**, Redoc or Scalar turn it into a browsable page.
- Generate the description from code, or write it first and check the code against it. Either way, check in CI that they match.
- Include authentication, examples and errors.
- Protect or disable the docs page in production for private APIs. Hiding it does not secure the API.
- Document WebSocket and message events separately, for example with AsyncAPI.

## Pagination

| Type | How | Use when |
|---|---|---|
| Offset | `?page=3&limit=20` | Small, stable lists where users jump to a page |
| Cursor | `?after=<cursor>&limit=20` | Large or fast-changing lists, feeds |

Offset gets slower on deep pages and can skip or repeat items when data changes. A cursor needs a stable, unique sort order.

## Versioning

Changing an API can break apps already installed on users' phones.

- **Usually safe:** adding an endpoint or an optional request field, or a response field if clients ignore unknown ones.
- **Breaking:** removing or renaming a field, changing its type or meaning, making a field required, changing errors clients depend on.
- Prefer compatible changes. Create a new version only for breaking ones.
- Put the version in the path (`/v1/orders`) or a header, and stay consistent.
- Before removing an old version, announce a date, check who still uses it and give migration steps.
