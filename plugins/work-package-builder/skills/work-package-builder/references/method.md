# Work Package Method

## Core Model

A work package is a portable execution environment made of small text files. Its job is to let another agent recover enough context to act without relying on chat history.

Use this model:

```text
Evidence -> Constraints -> Plan -> Validation -> Rollback -> Handoff
```

## Build Order

1. Capture identity.
   - Package ID
   - Created date
   - Owner or originating project
   - Active root candidates
   - Source logs or specs

2. Capture verified facts.
   - Use exact paths, URLs, commands, line references, hashes, or screenshots when available.
   - Mark unavailable checks as unavailable. Do not convert them into assumptions.

3. Define the execution boundary.
   - In scope
   - Out of scope
   - Forbidden actions
   - Required backups
   - Stop conditions

4. Write the execution plan.
   - Phase name
   - Task list
   - Inputs
   - Changed files or expected outputs
   - Completion criteria

5. Write validation before handoff.
   - Validation ID
   - How to run it
   - Pass condition
   - Evidence location
   - Blocked condition

6. Add prompts.
   - Main executor prompt
   - Reviewer prompt
   - Validation prompt
   - Optional domain-specific prompt

7. Add rollback.
   - Backup names
   - Restore commands or manual steps
   - Conditions that require rollback

8. Package and verify.
   - Parse JSON.
   - List all files.
   - Zip only after folder validation.

## File Design Rules

- Put stable reusable process in `WORK_PACKAGE_METHOD.md` or a skill, not every package.
- Put task facts in `01_CONTEXT.md`.
- Put commands in `03_EXECUTION_PLAN.md` only when they are already known to be valid for the target environment.
- Put speculative ideas in risks or open questions, not as executable steps.
- Keep the manifest machine-readable and the README human-readable.

## Naming

Use:

```text
YYYYMMDD_ShortTaskName_WorkPackage
```

Examples:

```text
20260617_HedgeSolver_VegaBox_WorkPackage
20260617_APIAuth_RateLimit_WorkPackage
20260617_ExcelReport_QA_WorkPackage
```

## Minimum Viable Package

If time is limited, create at least:

```text
MANIFEST.json
00_README.md
01_CONTEXT.md
03_EXECUTION_PLAN.md
04_VALIDATION_MATRIX.md
06_RISKS_AND_ROLLBACK.md
```

Do not omit validation or rollback for work that writes files, databases, cloud resources, or production systems.
