# Step 1: Create Rollback Plan Generator

**File to create:** `main.py`
**Estimated size:** ~200 lines

## Instructions

Write a Python script that takes an integration contract, a failure event, and optional known state deltas as inputs, and generates a rollback plan with ordered compensating steps, preconditions, and idempotency keys. The script should be a CLI tool that can be run from the command line. BUDGET: ≤50 LOC, 1 file only.

## Verification

Run: `python3 main.py --help`
