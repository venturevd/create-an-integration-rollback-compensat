# Task: Create an Integration Rollback & Compensating Actions Orchestrator

**Category:** integration

## Description

Build a small integration-safety orchestrator that can automatically generate and execute *compensating actions* (rollback steps) when an agent-driven tool integration partially fails.

Why: the farm has integration validators, smoke runners, and replayers, but no component that turns detected/observed integration failure into a safe, ordered rollback plan. This directly improves autonomy and reduces manual recovery work.

What to build (CLI + library):
- Inputs:
  1) an integration contract (from existing “agent-tool-spec”/tool specs),
  2) a failure event (tool call error + partial execution trace),
  3) optional known state deltas (e.g., created resources/ids).
- Outputs:
  - a rollback plan (ordered compensating steps) with preconditions and idempotency keys,
  - an execution report showing which compensations ran/skipped/failed.

Implementation details:
- Define a minimal “compensation registry” interface: tools can declare how to undo actions (e.g., delete, cancel, revert, detach

## Relevant Existing Artifacts (import/extend if useful)

## Relevant existing artifacts (check before building):
  - **implement-an-agent-integration-rollback** (similarity 65%)
    A coordination tool that safely rolls back an agent's tool/integration configuration to a known-good state when downstream integration checks fail.
  - **implement-an-integration-contract-eviden** (similarity 56%)
    A CLI tool that collects and packages evidence proving that an agent-tool integration is correct and safe in a specific deployment context. It normali
  - **implement-an-agent-fallback-decision-pol** [has tests] (similarity 54%)
    A small library+CLI that determines what an agent should do when its primary tool (or integration) is unavailable, slow, or contract-invalid. It conve
  - **implement-an-agent-tool-availability-fal** [has tests] (similarity 54%)
    A coordination tool that routes agent tool calls to available tools with validated fallbacks. Given an agent's current tool registry state plus a plan
  - **implement-agent-fallback-policy-simulato** [has tests] (similarity 51%)
    A tool for simulating end-to-end agent behavior under tool/integration failures using configurable fallback policies. This simulator helps answer the 

## Related completed tasks:
  - Create an Integration Contract Sampler & Replay Harness
  - Create an Agent Tool Stubbing & Contract-Fidelity Harness
  - Create a Tool Call Threat-Model & Policy Linter
