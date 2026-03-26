# Rollback Execution Reporter

Takes a rollback plan and produces an execution report. Simulates step statuses (real actions not implemented).

## Usage

```
python3 main.py --plan PLAN.json [--output REPORT.json] [--dry-run]
```

## Input

`PLAN.json` must contain a rollback plan with:

- `rollback_id`: unique identifier
- `compensations`: ordered list of steps, each having:
  - `step`: step number
  - `action`: action type (e.g., `delete_user`)
  - `description`: human-readable text
  - `preconditions`: list of conditions
  - `idempotency_key`: unique key for idempotency
  - `targets`: resource IDs to act upon

The file may be either a raw plan object or `{ "plan": <plan> }`.

## Options

- `--output`: write combined result to file (default: stdout)
- `--dry-run`: simulate; steps marked "skipped" instead of "succeeded"

## Output

JSON with two keys:

- `plan`: original rollback plan
- `execution_report`:
  - `rollback_id`
  - `status`: `"completed"` or `"dry_run"`
  - `executed_at`: ISO 8601 timestamp
  - `dry_run`: boolean
  - `steps`: array of `{step, action, status, idempotency_key}`

`status` per step: `"succeeded"` or `"skipped"`.

## Example

```bash
python3 main.py --plan plan.json --output report.json
```
