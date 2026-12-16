# bravura

## Project

A guitar practice app: generate fretboard and theory exercises, with mic note detection planned.
Planned stack: FastAPI, SQLite, HTMX and pytest-bdd. Tooling: uv, ruff, ty, prek, tombi.
It is also a learning project for BDD, design patterns, refactoring, debugging, GitHub workflows,
Python standards and maintaining a system.

## Commands

```sh
uv sync                        # install the project and dev tools at the versions in uv.lock
uv run prek run --all-files    # every hook against every file
uv run pytest                  # tests (they live in tests/, outside src/)
```

Tool versions come from `uv.lock`. Hooks run through `uv run`, so change versions with
`uv add --dev <package>`, not by editing `prek.toml`.

## Git and PRs

- GitHub Flow: branch from `main`, open a PR, merge by **squash only**. Never push to `main`
  (it is protected) and never force-push a shared branch.
- The PR title becomes the commit on `main`, so it must be in Conventional Commits form
  (`type: summary`, for example `ci: Add Dependabot config`). CI checks this.
- Hooks run on commit (commit-msg checks the message). Never bypass them with `--no-verify`
  unless explicitly asked.
- Claude may **draft** commit messages and PR descriptions from the diff. The maintainer edits and approves them.
- Never commit, push or open a PR unless asked to.

## Learning mode

This is a learning project: the maintainer writes the code by hand. Default to **Coach** mode:
explain, give hints, and review what has been written. Do not write code unless explicitly asked.
Boilerplate (config files, templates, scaffolding) is fine to write on request.

## Where Claude guidance and tooling goes

- **This repository:** only what is specific to bravura: `CLAUDE.md`, `.claude/skills/`, `.claude/agents/` and
  `.claude/settings.json`. Cloud sessions see the cloned repository but not `~/.claude/`, so
  any rule they must follow belongs here.
- **Personal (`~/.claude/`):** preferences and anything that is not specific to this project.
- **Trials:** try a new skill in `~/.claude/skills/<name>/SKILL.md` first. Once it is stable,
  move it here if it is repo-specific, or leave it personal.
- **Shared across machines:** if personal skills, hooks or output styles need to travel, house
  them in a separate Claude Code plugin repository.
- `LEARNING.md` and `IDEAS.md` stay out of the repository for now.
