# bravura

A guitar practice app: generate fretboard and theory exercises, with mic note detection planned.

## Development setup

Requires [uv](https://docs.astral.sh/uv/).

```bash
git clone git@github.com:NeyasG/bravura.git
cd bravura
uv sync
uv run prek install --hook-type pre-commit --hook-type commit-msg
```

Checks (also run in CI):

```bash
uv run prek run --all-files
uv run pytest
```

Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/) (`type(scope): summary`). PR titles do too, since PRs are squash-merged.

Hooks run through `uv run`, so ruff, ty and commitizen use the versions pinned in `uv.lock`.

To change one, use `uv add --dev <package>` rather than editing `prek.toml`.
