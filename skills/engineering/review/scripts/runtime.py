#!/usr/bin/env python3
"""Use the approved gstack launcher with review's own pinned runtime and binding."""
import importlib.util
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
SHARED = SKILL.parent / 'plan-eng-review/scripts/runtime.py'


if __name__ == '__main__':
    if not SHARED.is_file():
        raise SystemExit('Runtime unavailable: plan-eng-review shared launcher is missing. See references/runtime.md.')
    spec = importlib.util.spec_from_file_location('gstack_runtime', SHARED)
    launcher = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(launcher)
    raise SystemExit(launcher.main(SKILL, Path.home() / '.codex/skill-runtimes/review.json'))
