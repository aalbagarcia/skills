# skills

This repository contains my skills — reusable `SKILL.md` instruction bundles
for Claude Code and other tools that support the [Agent Skills](https://agentskills.io/)
format.

## Requirements

This repository relies on [mise](https://mise.jdx.dev/) to install skills for
supported providers. See the [mise installation docs](https://mise.jdx.dev/installing-mise.html)
for setup instructions.

## Skills

### coding-mentor

Coaches you through writing code yourself instead of writing it for you, so
you keep building real skill in a language instead of losing it to
over-delegation on AI tools. It only activates when you explicitly ask for
it (e.g. "enable coding mentor in exercise mode"), and offers four modes:
exercise practice (Exercism, Codewars, Project Euler, Advent of Code),
openspec project-task work, ad-hoc project tasks, and tutorial/book
practice. See [`coding-mentor/SKILL.md`](coding-mentor/SKILL.md) for details.

**Install:**

```sh
mise run enable-coding-mentor --claude --opencode
```

Pass whichever of the supported providers you want to link the skill for.
Currently supported: `--claude` (Claude Code), `--opencode` (OpenCode).
