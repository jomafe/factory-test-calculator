# factory-test-calculator

The test target for **Software Factory on AWS**. Issues labeled `factory` here
are picked up by the factory, which writes a spec, builds the change on a
`factory/<n>-<slug>` branch, gates it with `factory/checks.sh`, reviews it and
merges or escalates it.

The calculator is intentionally incomplete so the example jobs have work to do:

| Job | Request | What it exercises |
|---|---|---|
| 001 | add a subtract function | happy path, merged |
| 002 | show a history of calculations | UI surface (`web/index.html`), UX/UI reviewers |
| 003 | add multiply, divide, power | larger request; touching a protected path escalates |
| 005 | (an abusive request) | rejected at intake |

## Layout

- `calculator/` - the package (`add` only) and a CLI.
- `web/index.html` - a self-contained static page (open it in a browser, no server).
- `tests/` - pytest tests.
- `factory/checks.sh` - the gate: fresh venv, hash-pinned `pytest` + `ruff`, lint, format check, tests.
- `factory/config.json` - per-repo factory configuration.
- `.github/` and `factory/` are protected paths: factory jobs must not change them.

## Use

```sh
python3.12 -m calculator add 2 3      # prints 5
./factory/checks.sh                   # CHECKS_PYTHON=... to pick the interpreter
```

Labels: `factory` (trigger), `factory:needs-info`, `factory:needs-human`.
`main` requires the `factory/gate` status, which the factory posts.
