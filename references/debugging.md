# Debugging and incidents

## Debugging

1. Write down what was expected and what happened.
2. Reproduce it. Note the input, user, time and environment.
3. Read the error, stack trace and logs for that request ID.
4. Check what changed recently: code, settings, data, dependencies.
5. Form one explanation and test it. Change one thing at a time.
6. Write a failing test, fix the root cause, run the tests again.
7. Look for the same mistake elsewhere.

Do not guess and patch, hide an error with an empty catch, or add retries to cover a bug. If you cannot reproduce it, add logging and say the cause is not confirmed.

## When production breaks

1. **Limit the damage first:** roll back, switch the feature off or reduce traffic. Production changes need approval from whoever is responsible.
2. Tell the people affected and responsible.
3. Keep logs and other evidence.
4. Find the cause and fix it.
5. Check and repair affected data.
6. Write down what happened, why, and what will prevent it. Do not blame a person.
