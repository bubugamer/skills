---
name: subagent-driven-development
description: Execute an agreed implementation plan one reviewable task at a time with separate implementer and reviewer subagents, test evidence, and a progress ledger. Explicit selection is required.
---

# Subagent-Driven Development

Use the pinned Superpowers workflow for an agreed implementation plan with tasks that can be implemented and reviewed separately. Read [runtime.md](references/runtime.md) to locate the pinned English workflow, verify the checkout, and resolve its supporting material. Read the upstream entry before starting work.

Confirm the plan and target repository from the request. Each task needs a stable heading such as `### Task 1: Migrate the first caller`, its dependencies, a checkable outcome, and the verification it requires. Keep `Task` in the headings even when the plan is in Chinese. An existing plan can supply these inputs.

Use an isolated working tree and the upstream preflight scan. Follow the upstream loop for task briefs, fresh implementers, independent task reviews, fixes, and a final whole-branch review. Keep the target repository as the working directory when running the pinned helper scripts. Use the current Codex agent tools and supported options with task-specific context for each dispatch. The current user request and project rules govern delegation, scope, commits, and other operations.

Record each approved task's implementation range, actual checks, review verdicts, and any plan decision in the plan's progress file. Mark a task complete after its required checks and both review verdicts pass. If a critical acceptance criterion or required check remains unmet after the upstream fix loop, retain the blocker and keep its dependent tasks pending. Nonblocking deferrals can be recorded with their rationale and follow-up. Resume from the plan-specific record and Git history.

Finish with the upstream branch review, the actual verification evidence, and a report of any remaining work. Preserve the progress file for resumption or handoff. Apply the host's and project's current authorization to publication, merge, deployment, and cleanup.

Reply in Chinese.
