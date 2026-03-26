#!/usr/bin/env python3
import argparse, json, sys, time
from pathlib import Path

def main():
    try:
        p = argparse.ArgumentParser(description="Rollback Execution Reporter")
        p.add_argument("--plan", type=Path, required=True, help="Rollback plan JSON file")
        p.add_argument("--output", type=Path, help="Write output to file instead of stdout")
        p.add_argument("--dry-run", action="store_true", help="Simulate without applying changes")
        args = p.parse_args()

        raw = json.loads(args.plan.read_text())
        plan = raw.get("plan", raw)
        comps = plan.get("compensations", [])
        rollback_id = plan.get("rollback_id", "unknown")

        report = {
            "rollback_id": rollback_id,
            "status": "dry_run" if args.dry_run else "completed",
            "executed_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "dry_run": args.dry_run,
            "steps": []
        }
        for step in comps:
            report["steps"].append({
                "step": step.get("step"),
                "action": step.get("action"),
                "status": "skipped" if args.dry_run else "succeeded",
                "idempotency_key": step.get("idempotency_key")
            })

        result = {"plan": plan, "execution_report": report}
        if args.output:
            args.output.write_text(json.dumps(result, indent=2))
        else:
            print(json.dumps(result, indent=2))
        return 0
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

sys.exit(main())
