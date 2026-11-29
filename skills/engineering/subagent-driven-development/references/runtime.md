# Superpowers runtime

Read `upstream_commit` from the skill's ORIGIN.json. The pinned checkout lives outside skill discovery roots, at `~/.codex/skill-runtimes/superpowers/<upstream_commit>`. It requires Git, Bash, and a Codex session with available and authorized implementer and reviewer subagents.

Before use, check that `git -C <checkout> rev-parse HEAD` equals the approved revision and that `git -C <checkout> status --porcelain --untracked-files=all` is empty. Read `skills/subagent-driven-development/SKILL.md` there in full, with its references and templates as directed. Resolve its relative paths from that upstream directory. Run its helper scripts by absolute path, from the target working tree.

Use the checkout's Codex reference at `skills/using-superpowers/references/codex-tools.md` for the platform mapping. Read the upstream worktree, test-driven development, verification, debugging, reviewer, and branch-finishing material as references for the applicable steps. The personal entry's task completion and authority rules apply throughout. In particular, keep the plan ledger and label work blocked when a required acceptance check fails. If subagents are unavailable or outside the task's scope, identify that as a blocker to independent review and use in-session implementation only when that method is selected.

## Setup on another machine

Clone the upstream Git repository into the path above and check out the revision recorded in ORIGIN.json in detached HEAD mode. The collection installer registers the personal entry separately. The pinned checkout supplies private runtime material without marketplace registration or initialization hooks. If the path contains an existing checkout, verify its revision and cleanliness before using it. Resolve a mismatch without replacing another installation.

For an installation check, run the pinned upstream `tests/claude-code/test-sdd-workspace.sh` with Bash. It exercises the helper scripts in temporary repositories. A passing installation check verifies helper behavior. Actual implementation and independent review need a target plan and an authorized development session.
