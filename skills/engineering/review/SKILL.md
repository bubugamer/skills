---
name: review
description: Review implemented code against its plan and intended behavior. Inspect the diff, affected callers, regression risks, and verification evidence using gstack's review workflow.
---

# Implementation Review

Use gstack's pinned Codex rendering. This entry connects the complete upstream review and verification method to the personal collection.

## Load the workflow

Resolve this folder from the loaded SKILL.md. Run `python3 scripts/runtime.py check` from this folder, or use the absolute script path while keeping the target repository as the working directory. Read the returned `entrypoint` and `preamble` in full, in chunks when needed. Resolve upstream relative references from that entrypoint, including its sibling QA sections and templates.

If the check fails, read [runtime.md](references/runtime.md) and report the missing dependency. Repair installation only within the current authorization.

## Review the implementation

Establish the selected plan, intended outcomes, repository, baseline and changes under review. Include selected uncommitted and untracked code. An explicit baseline also supports reviewing changes made on the default branch; use it in place of upstream's branch-only early exit. When no plan is available, review the code and state that plan adherence is unverified.

Apply the upstream plan-completion audit, critical and informational checklist passes, sideways sweep through affected callers, and required functional verification. For plans exceeding upstream's 50-item extraction limit, review all items in named batches and report coverage. Distinguish plan compliance, code correctness and demonstrated effects. Cite code, commands and actual outcomes; keep missing or blocked checks visible.

This entry runs in report-only mode: replace upstream's Fix-First mutations with findings, proposed remedies and verification requirements. Code fixes, new tests, setup and broader changes follow the user's current authorization. Preserve existing work and report files changed by verification. A partial review remains partial: accurately report skipped agents, outside reviewers, unavailable browser coverage and incomplete upstream contracts.

Run upstream shell blocks through `python3 scripts/runtime.py shell`, passing each block on standard input and keeping the target repository as the working directory. The launcher supplies the pinned tools and separate local state. Current instructions, project rules, available host tools and existing authorizations govern every action. Use available host question and web tools for their upstream equivalents; extra agents and outside models require existing authorization.

Framework onboarding, telemetry enrollment, self-upgrades, automatic skill chaining and cross-project learning are outside this entry's task. Shared QA documents are verification references, not separately registered skills.

Finish with the reviewed revision and scope, plan-item status, prioritized findings with evidence, actual verification results, remaining gaps and a conclusion about the intended outcomes. Passing tests alone does not establish plan completion or the claimed effect.

Reply in Chinese.
