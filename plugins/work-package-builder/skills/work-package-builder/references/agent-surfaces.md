# Agent Surface Notes

## Shared Skill Format

Most file-aware agent skill systems can consume this shape:

```text
skill-name/
  SKILL.md
  scripts/
  references/
  assets/
```

`SKILL.md` should start with YAML frontmatter containing at least `name` and `description`. Keep reusable details in `references/` and deterministic helpers in `scripts/`.

## Codex

Local Codex in this environment discovers personal skills under:

```text
C:\Users\<user>\.codex\skills\<skill-name>\SKILL.md
```

A Codex skill may also include:

```text
agents/openai.yaml
```

Use this for UI metadata such as `display_name`, `short_description`, and `default_prompt`.

Codex-oriented work packages may mention:

- `apply_patch` for manual file edits
- local shell commands
- local test commands
- exact workspace paths
- plan/checklist updates when supported by the harness

Avoid putting Codex-only tool names in the core execution plan when the package is intended for multiple agents. Put them in `05_AGENT_PROMPTS.md` under a Codex executor prompt.

## Claude Code

Claude Code skills are also folder-based `SKILL.md` packages. Official Claude documentation describes skills as directories with `SKILL.md` plus optional bundled files that Claude loads progressively when relevant.

Claude Code-oriented packages should avoid Codex-only tool names. Prefer:

- "read these files in order"
- "use the available shell"
- "use the edit mechanism provided by your environment"
- "run these commands if available"

If adding Claude-specific invocation text, place it in `05_AGENT_PROMPTS.md` as a Claude executor prompt. Keep the core files agent-neutral.

## Generic File-Aware Agents

For agents without a formal skill system:

1. Zip the work package folder.
2. Give the agent this instruction:

```text
Unzip this package. Read MANIFEST.json and 00_README.md first. Then read files in manifest execution_order. Execute only the steps in 03_EXECUTION_PLAN.md. Use 04_VALIDATION_MATRIX.md for completion and 06_RISKS_AND_ROLLBACK.md for stop/rollback decisions.
```

3. If the agent cannot access local files, paste `00_README.md`, `01_CONTEXT.md`, `03_EXECUTION_PLAN.md`, and `04_VALIDATION_MATRIX.md` in that order.

## Adapter Rule

The package core stays portable. Agent-specific differences live in:

- skill metadata files
- `05_AGENT_PROMPTS.md`
- `references/agent-surfaces.md`
- wrapper scripts

Do not fork the entire package per agent unless the execution environment truly differs.
