---
name: work-package-builder
description: Use when a user wants to turn a task, investigation, implementation plan, review finding, handoff, or recurring workflow into a portable multi-file AI execution package for Codex, Claude Code, or other file-aware agents.
---

# Work Package Builder

## Overview

Create a portable task folder that lets another AI agent execute work from evidence, constraints, steps, validation, rollback, and handoff files instead of a single fragile prompt.

## Required Workflow

1. Identify the task type and target agent surface.
2. Separate verified facts from instructions. Never place assumptions in the same section as evidence.
3. Create a package folder with a manifest, entrypoint, context, scope, execution plan, validation matrix, risks, prompts, checklist, and references.
4. Include agent-specific adapters only when needed; keep the core workflow agent-neutral.
5. Validate the package before handing it off.

## Standard Package Shape

```text
YYYYMMDD_TaskName_WorkPackage/
  MANIFEST.json
  00_README.md
  01_CONTEXT.md
  02_SCOPE_AND_RULES.md
  03_EXECUTION_PLAN.md
  04_VALIDATION_MATRIX.md
  05_AGENT_PROMPTS.md
  06_RISKS_AND_ROLLBACK.md
  07_HANDOFF_REPORT_TEMPLATE.md
  CHECKLIST.md
  references/
    INDEX.md
```

Use `WORK_PACKAGE_METHOD.md` only when the user explicitly asks to include the reusable methodology inside the package.

## File Responsibilities

| File | Purpose |
|---|---|
| `MANIFEST.json` | Machine-readable package ID, date, roots, read order, outputs, hard stop conditions |
| `00_README.md` | Human entrypoint, objective, quick start, stop conditions |
| `01_CONTEXT.md` | Verified facts, source evidence, unknowns, contradictions |
| `02_SCOPE_AND_RULES.md` | In scope, out of scope, constraints, forbidden actions |
| `03_EXECUTION_PLAN.md` | Phase-by-phase executable tasks with completion criteria |
| `04_VALIDATION_MATRIX.md` | Test IDs, method, pass criteria, evidence location |
| `05_AGENT_PROMPTS.md` | Ready-to-use prompts for executor, reviewer, validator |
| `06_RISKS_AND_ROLLBACK.md` | Risks, mitigations, rollback procedure |
| `07_HANDOFF_REPORT_TEMPLATE.md` | Final answer/report contract |
| `CHECKLIST.md` | Operator checklist |
| `references/INDEX.md` | Source files, logs, docs, URLs, commands |

## Creation Modes

### Manual Mode

Use when the task has rich domain context or requires careful judgment. Write each file explicitly and cite the evidence paths.

### Scripted Starter Mode

Use when the user wants a reusable skeleton quickly. Run:

```powershell
python "<skill_dir>\scripts\create_work_package.py" --help
```

Then fill the generated placeholders from actual evidence.

## Agent Surface Selection

- For Codex-specific packages, include commands, file paths, test commands, and expected local tool usage. See `references/agent-surfaces.md`.
- For Claude Code packages, include slash-skill invocation guidance and avoid relying on Codex-only tool names. See `references/agent-surfaces.md`.
- For generic agents, keep instructions file-system based: "read these files in order, then execute."

## Validation

Before final handoff:

1. Parse `MANIFEST.json` with a JSON parser.
2. List package files and confirm every manifest entry exists.
3. If a zip is requested, inspect the zip contents.
4. Confirm every execution step has a validation or stop condition.
5. Record any uncertainty in `01_CONTEXT.md` or `06_RISKS_AND_ROLLBACK.md`, not in the plan as fact.

## Common Mistakes

| Mistake | Fix |
|---|---|
| Single long prompt with mixed facts and instructions | Split into context, scope, plan, validation |
| Evidence omitted because "the agent can infer it" | Add source paths and uncertainty explicitly |
| Agent-specific tool names in the core plan | Move to agent adapter prompt |
| No rollback section | Add backup and restore procedure before write steps |
| Validation says "check it works" | Define pass/fail criteria and evidence location |

## References

- `references/method.md`: detailed reusable package method
- `references/agent-surfaces.md`: Codex, Claude Code, and generic agent adapter notes
- `references/pressure-tests.md`: scenarios to test whether the skill is being followed
