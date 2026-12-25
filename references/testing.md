# Testing

## Which test for what

| Type | Checks | Example |
|---|---|---|
| Unit | One rule, no network or database | Discount cannot exceed the price |
| Integration | Your code with a real disposable dependency | Unique constraint blocks a duplicate |
| Contract | API or event shape stays compatible | Response still has `id` and `status` |
| End to end | A few critical user journeys | Sign up, order, pay |

Write many unit tests, a solid set of integration tests, and few end-to-end tests. Choose by risk, not by count.

## What to try to break

- Happy path
- Missing, empty, huge or wrongly formatted input
- Boundaries: 0, 1, maximum, maximum + 1
- Wrong user, no login, expired token, another tenant's data
- The same request twice
- Two requests at the same moment
- Dependency slow, down or returning an error
- Process restarting halfway
- Invalid state change, such as cancelling a delivered order
- Time zones, rounding, month ends

Include injection, replay, rate limits and file uploads where they apply.

## Shape of a test

```
Arrange: an order that is already paid
Act:     try to pay it again
Assert:  a conflict error, and no second charge
```

Assert the effect (rows, charges, messages), not only the status code.

## Fixing a bug

See `debugging.md`.

## Good habits

- Name the behaviour: `rejects_payment_for_cancelled_order`.
- Keep tests independent and repeatable, with synthetic data.
- Do not mock the database when testing SQL or transactions, and use the same engine as production.
- Do not use fixed sleeps; wait for a condition with a time limit.
- When fixing a bug, first write a test that fails.
- Never test against production.
- High coverage does not prove correctness.
