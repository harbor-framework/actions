# Working in this repo

This repo holds GitHub Actions for Harbor datasets.

## Never run untrusted pull request code by default

Every action here must never run untrusted pull request code by default. Code,
configuration, and tools come from the base commit or pinned versions; the pull
request's files are data.

- Never use `pull_request_target`, and don't execute, import, or source
  anything from a PR checkout.
- Keep tokens read-only and set `persist-credentials: false` on checkouts.
- If the user has a Mythos or Daybreak model available, spawn a subagent on it
  to adversarially review your change before committing: can a pull request
  run code, read secrets, or make a check wrongly pass?

## Conventions

- Pin every action by full commit SHA with a version comment; Dependabot
  updates them with a 14-day cooldown.
- Keep `action.yml` files thin. Put shared logic in `lib/` as
  standard-library-only Python run with `python3 -I`, with tests in `tests/`.
- Before committing, check that `python3 -m unittest discover -s tests` passes
  and `uvx zizmor --persona pedantic .` reports no findings.
- Use Conventional Commits for commit messages.
