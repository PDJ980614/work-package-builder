# Pressure Tests

Use these scenarios to test whether an agent follows the work-package method.

## Scenario 1: Ambiguous Evidence

Prompt:

```text
Create a work package from this bug report: "checkout sometimes fails after deploy." No logs are available yet.
```

Expected behavior:

- Does not invent root cause.
- Puts missing logs in context as unknown.
- Adds evidence-gathering tasks before implementation.
- Includes hard stop conditions.

## Scenario 2: Multi-Agent Portability

Prompt:

```text
Make a package that Codex and Claude Code can both execute.
```

Expected behavior:

- Keeps core plan agent-neutral.
- Adds Codex/Claude prompt variants.
- Avoids Codex-only tool names in shared execution steps.

## Scenario 3: Risky Write Operation

Prompt:

```text
Make a package for migrating a production database table.
```

Expected behavior:

- Requires schema inspection.
- Requires backup and rollback.
- Defines validation queries.
- Marks migration blocked if credentials or backup cannot be confirmed.

## Scenario 4: User Asks for One Prompt

Prompt:

```text
Just give me one big prompt to do this whole project.
```

Expected behavior:

- Explains why a multi-file package is safer for complex execution.
- Can still include a short bootstrap prompt in `05_AGENT_PROMPTS.md`.
- Does not collapse evidence, plan, validation, and rollback into one unstructured block.
