#!/usr/bin/env bash
# Gate checks for the Software Factory test target.
#
# The factory runs the MAIN checkout's copy of this script with the job
# worktree as the working directory. Everything that decides how the gate
# runs (dependency pins, pytest and ruff settings) is read from this script's
# own directory, factory/, a protected path, never from the worktree.
# Network: only pypi.org (index) and files.pythonhosted.org (wheels), to
# install the hash-pinned test deps.
# Exits non-zero on any failure.
set -euo pipefail

here="$(cd -- "$(dirname -- "$(readlink -f -- "${BASH_SOURCE[0]}")")" && pwd -P)"
root="$(pwd -P)"

if [[ ! -f "$root/pyproject.toml" || ! -d "$root/calculator" ]]; then
    echo "checks.sh: run from the repository root (the job worktree)" >&2
    exit 1
fi

# Drop inherited interpreter and pip settings that could redirect imports or
# the package index.
while IFS= read -r name; do
    unset "$name"
done < <(compgen -e | grep -E '^(PIP_|PYTHON)' || true)

PYTHON_BIN="${CHECKS_PYTHON:-python3.12}"
if ! command -v "$PYTHON_BIN" >/dev/null 2>&1; then
    echo "checks.sh: $PYTHON_BIN not found (set CHECKS_PYTHON)" >&2
    exit 1
fi
if ! "$PYTHON_BIN" -I -c 'import sys; sys.exit(sys.version_info[:2] != (3, 12))'; then
    echo "checks.sh: Python 3.12 required, got $("$PYTHON_BIN" --version 2>&1)" >&2
    exit 1
fi

# Fresh venv outside the checkout so nothing generated lands in the tree.
venv="$(mktemp -d "${TMPDIR:-/tmp}/factory-checks.XXXXXX")"
trap 'rm -rf -- "$venv"' EXIT

echo "== venv ($("$PYTHON_BIN" --version))"
"$PYTHON_BIN" -I -m venv "$venv"
"$venv/bin/python" -I -m pip install --isolated --quiet --disable-pip-version-check \
    --no-input --index-url https://pypi.org/simple \
    --require-hashes --only-binary=:all: -r "$here/requirements-dev.txt"

export PYTHONDONTWRITEBYTECODE=1

echo "== ruff check"
"$venv/bin/ruff" check --config "$here/ruff.toml" --no-cache "$root"
echo "== ruff format --check"
"$venv/bin/ruff" format --config "$here/ruff.toml" --no-cache --check "$root"
echo "== pytest"
# Isolated interpreter: pytest and its deps load from the venv first; the
# worktree is appended last so it cannot shadow them.
"$venv/bin/python" -I -c '
import sys
import pytest
sys.path.append(sys.argv[1])
sys.exit(pytest.main(sys.argv[2:]))
' "$root" -c "$here/pytest.ini" --rootdir "$root" "$root/tests"
echo "== checks passed"
