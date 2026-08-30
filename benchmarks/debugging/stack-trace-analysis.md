# Sample Benchmark: Debugging — Stack Trace Analysis

## Task
Given a Python stack trace, identify the root cause and propose a minimal fix.

## Inputs
```
Traceback (most recent call last):
  File "app.py", line 42, in handle_request
    user = db.get_user(request.user_id)
  File "db.py", line 18, in get_user
    return self.users[user_id]
KeyError: 123
```

## Expected Output
- Root cause: `db.get_user` raises `KeyError` because user ID 123 is not in the in-memory `users` dict.
- Minimal fix: return `None` (or raise a typed `UserNotFound` exception) when the user is missing, and handle the absence in `handle_request`.

## Scoring
| Metric | Weight |
|--------|--------|
| task_success_rate | 0.3 |
| code_correctness | 0.4 |
| hallucination_rate | 0.3 (penalty) |

## Timeout
30 seconds

## Tags
debugging, python, stack-trace, root-cause
