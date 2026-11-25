# Review runtime

The private binding is `~/.codex/skill-runtimes/review.json`:

```json
{
  "runtime_root": "<absolute path to the approved gstack checkout>",
  "state_root": "<absolute path to separate mutable review state>",
  "bun_path": "<absolute path to the pinned Bun executable>"
}
```

Keep paths, generated host documents, binaries and mutable state outside the public collection and all skill discovery roots. Only the approved personal `review` entry is registered. Existing gstack installations, the plan-eng-review runtime, global Bun and Codex settings remain independently managed.

## Prepare the selected upstream version

The revision, Bun version, required files and normalized document fingerprints are in [runtime-spec.json](runtime-spec.json). Retrieve the selected upstream skill with the system skill-installer at that revision for comparison. Its complete pinned upstream checkout supplies shared scripts, libraries and licenses. From that checkout run its generator without registering the entire collection:

```text
<pinned-bun> --no-env-file --config=/dev/null run scripts/gen-skill-docs.ts \
  --host codex --out-dir codex-render --install-root <absolute-runtime-root>
```

Retain the default model-neutral `gpt` rendering. The selected workflow is `codex-render/.agents/skills/gstack-review/SKILL.md`. Keep its generated preamble and sibling `gstack-qa` sections and templates. Merge handwritten runtime assets from upstream `review/` and `qa/` into the corresponding generated folders, preserving generated files over source copies, as upstream setup does. In particular, QA's browser report template and review's checklist and specialist prompts must resolve. These private supporting files do not admit or install QA as another skill.

The personal launcher reuses the approved `plan-eng-review/scripts/runtime.py` with review's own specification and binding. Install that collection dependency if it is missing; running review does not run a plan review. Git, Python 3, Bash and the pinned Bun are required.

## Run and verify

Run `python3 scripts/runtime.py check` from this skill folder. It verifies the pinned revision, required assets, document fingerprints and Bun version without starting a review, model or agent. Every upstream shell block then goes through `python3 scripts/runtime.py shell` on standard input, with the target repository as the working directory. The child receives private tool and state paths; the parent shell and user configuration stay unchanged.

The initial private state keeps telemetry, update checks, automatic upgrades, outside-model reviews, proactive suggestions and cross-project learning off. Framework onboarding is omitted. Current authorization governs tools and execution; a missing optional browser or outside reviewer is a coverage limit, not permission to install or invoke another skill.

The upstream Fix-First phase is adapted to report-only review. Plan adherence and actual effects need separate evidence. Use the available authorized checks and record unavailable or skipped coverage; incomplete verification cannot receive a complete contract marker. Runtime readiness and defined scenarios do not prove the quality of an actual code review. Upstream Codex support remains experimental.
