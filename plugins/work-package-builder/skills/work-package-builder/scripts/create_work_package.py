#!/usr/bin/env python3
"""Create a starter multi-file AI work package."""

from __future__ import annotations

import argparse
import json
import re
import shutil
from datetime import date
from pathlib import Path


def slugify(value: str) -> str:
    value = re.sub(r"[^A-Za-z0-9가-힣_-]+", "_", value.strip())
    value = re.sub(r"_+", "_", value).strip("_")
    return value or "Task"


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def package_files(package_id: str, title: str, today: str, roots: list[str], source_logs: list[str], include_method: bool) -> dict[str, str]:
    manifest = {
        "package_id": package_id,
        "title": title,
        "version": "0.1.0",
        "created_at": today,
        "status": "draft",
        "canonical_root_candidates": roots,
        "source_logs": source_logs,
        "execution_order": [
            "00_README.md",
            "01_CONTEXT.md",
            "02_SCOPE_AND_RULES.md",
            "03_EXECUTION_PLAN.md",
            "04_VALIDATION_MATRIX.md",
            "05_AGENT_PROMPTS.md",
            "06_RISKS_AND_ROLLBACK.md",
            "07_HANDOFF_REPORT_TEMPLATE.md",
            "CHECKLIST.md",
            "references/INDEX.md",
        ],
        "hard_stop_conditions": [
            "Active work target cannot be identified",
            "Required backup cannot be created before a write operation",
            "Evidence contradicts the execution plan",
            "Validation cannot be performed and no approved fallback exists",
        ],
    }
    if include_method:
        manifest["execution_order"].insert(1, "WORK_PACKAGE_METHOD.md")

    files: dict[str, str] = {
        "MANIFEST.json": json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        "00_README.md": f"""# {title}

Created: {today}

## Objective

TODO: State the concrete outcome this package exists to produce.

## Quick Start

1. Read `MANIFEST.json`.
2. Read files in `execution_order`.
3. Execute only `03_EXECUTION_PLAN.md`.
4. Use `04_VALIDATION_MATRIX.md` to decide completion.
5. Use `06_RISKS_AND_ROLLBACK.md` for stop and rollback decisions.

## Hard Stops

- Stop if verified evidence is missing for a write operation.
- Stop if backups cannot be created.
- Stop if the target environment differs from this package and the difference affects execution.
""",
        "01_CONTEXT.md": f"""# Context

Created: {today}

## Verified Facts

- TODO: Add only facts verified from files, logs, commands, URLs, screenshots, or user-provided artifacts.

## Source Evidence

{chr(10).join(f'- `{p}`' for p in source_logs) if source_logs else '- TODO: Add source paths or URLs.'}

## Unknowns

- TODO: List missing checks and unavailable evidence.

## Contradictions

- TODO: List any conflict between documents, code, outputs, or assumptions.
""",
        "02_SCOPE_AND_RULES.md": f"""# Scope and Rules

Created: {today}

## In Scope

- TODO

## Out of Scope

- TODO

## Constraints

- Do not invent data.
- Keep agent-specific tool assumptions out of the core plan.
- Require backups before write operations.

## Forbidden Actions

- TODO
""",
        "03_EXECUTION_PLAN.md": f"""# Execution Plan

Created: {today}

## Phase 0. Preflight

Tasks:

1. Confirm active root or target environment.
2. Confirm input artifacts.
3. Create required backups.
4. Record blocked conditions.

Completion criteria:

- TODO

## Phase 1. Execute

Tasks:

1. TODO

Completion criteria:

- TODO

## Phase 2. Verify and Handoff

Tasks:

1. Run validation matrix.
2. Record final evidence.
3. Complete handoff report.
""",
        "04_VALIDATION_MATRIX.md": f"""# Validation Matrix

Created: {today}

| ID | Check | Method | Pass Criteria | Evidence |
|---|---|---|---|---|
| VAL-001 | Target identified | TODO | TODO | TODO |
| VAL-002 | Backups created | TODO | TODO | TODO |
| VAL-003 | Execution completed | TODO | TODO | TODO |
| VAL-004 | Final output verified | TODO | TODO | TODO |

Blocked checks must be marked `BLOCKED`, not silently converted to pass.
""",
        "05_AGENT_PROMPTS.md": f"""# Agent Prompts

Created: {today}

## Generic Executor

```text
Unzip or open this package. Read MANIFEST.json and 00_README.md first. Then read files in manifest execution_order. Execute only 03_EXECUTION_PLAN.md. Use 04_VALIDATION_MATRIX.md for completion and 06_RISKS_AND_ROLLBACK.md for stop or rollback decisions.
```

## Codex Executor

```text
Use the local filesystem and available shell/edit tools. Keep edits scoped to 03_EXECUTION_PLAN.md. Validate before claiming completion.
```

## Claude Code Executor

```text
Read the package files in order. Use your available file editing and shell tools. Avoid assuming Codex-specific tool names.
```
""",
        "06_RISKS_AND_ROLLBACK.md": f"""# Risks and Rollback

Created: {today}

## Risks

| Risk | Impact | Mitigation |
|---|---|---|
| TODO | TODO | TODO |

## Rollback

1. TODO: Identify changed artifacts.
2. TODO: Restore from backup.
3. TODO: Re-run validation.

## Stop Conditions

- TODO
""",
        "07_HANDOFF_REPORT_TEMPLATE.md": f"""# Handoff Report Template

Created: {today}

## Summary

- Status:
- Target:
- Output:

## Changed Files

| File | Change | Backup |
|---|---|---|
|  |  |  |

## Validation Results

| ID | Result | Evidence |
|---|---|---|
| VAL-001 |  |  |

## Open Issues

-
""",
        "CHECKLIST.md": f"""# Checklist

Created: {today}

- [ ] Read manifest
- [ ] Confirm target
- [ ] Confirm evidence
- [ ] Create backups
- [ ] Execute plan
- [ ] Run validation matrix
- [ ] Complete handoff report
""",
        "references/INDEX.md": f"""# Reference Index

Created: {today}

## Sources

{chr(10).join(f'- `{p}`' for p in source_logs) if source_logs else '- TODO'}

## Commands

- TODO

## Notes

- TODO
""",
    }
    if include_method:
        files["WORK_PACKAGE_METHOD.md"] = """# Work Package Method

Use this package as:

Evidence -> Constraints -> Plan -> Validation -> Rollback -> Handoff

Keep facts, instructions, risks, and final reporting in separate files.
"""
    return files


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a starter multi-file AI work package.")
    parser.add_argument("--output-parent", required=True, help="Directory that will contain the package folder.")
    parser.add_argument("--task-name", required=True, help="Short task name used in the folder name.")
    parser.add_argument("--title", help="Human-readable package title.")
    parser.add_argument("--date", default=date.today().isoformat(), help="Creation date, default today.")
    parser.add_argument("--root-candidate", action="append", default=[], help="Candidate project root path. Can be repeated.")
    parser.add_argument("--source-log", action="append", default=[], help="Source log/spec path or URL. Can be repeated.")
    parser.add_argument("--include-method", action="store_true", help="Include WORK_PACKAGE_METHOD.md in the generated package.")
    parser.add_argument("--zip", action="store_true", help="Also create a .zip next to the package folder.")
    args = parser.parse_args()

    yyyymmdd = args.date.replace("-", "")
    package_id = f"{yyyymmdd}_{slugify(args.task_name)}_WorkPackage"
    title = args.title or args.task_name
    package_dir = Path(args.output_parent) / package_id

    if package_dir.exists():
        raise SystemExit(f"Refusing to overwrite existing package: {package_dir}")

    for rel, text in package_files(package_id, title, args.date, args.root_candidate, args.source_log, args.include_method).items():
        write(package_dir / rel, text)

    manifest_path = package_dir / "MANIFEST.json"
    json.loads(manifest_path.read_text(encoding="utf-8"))

    if args.zip:
        zip_base = package_dir
        shutil.make_archive(str(zip_base), "zip", root_dir=package_dir.parent, base_dir=package_dir.name)

    print(package_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
