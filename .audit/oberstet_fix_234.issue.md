Issue:    crossbario/wamp-xbr#234
Title:    Release xbr 26.11.1 (coordinated WAMP group release)
URL:      https://github.com/crossbario/wamp-xbr/issues/234
State:    OPEN at freeze
Author:   @oberstet
Updated:  2026-11-30T16:36:46Z
Comments: 0
Frozen:   2026-11-30T16:42:21Z by `just new-branch`
SHA-256:  60bc34e11188983aba1309466c134aed47c7f26485227bf7034a925fb97b6787 (of everything below the line)

---


## Summary

Cut the stable release **xbr 26.11.1** (4th in the coordinated WAMP 26.11.1
train: txaio → zlmdb → cfxdb → **xbr** → crossbar).

The branch is at `26.11.1.dev1`. **No functional library changes** this cycle —
CI / typing / contracts-toolchain maintenance since **26.10.1** (the bitarray /
PyPy import fix already shipped in 26.10.1).

## What's in it (since v26.10.1)

- ty type-checking: use the renamed `import-not-found` rule (#217); follow
  0.0.100's renamed rule names (#223); fix the 83 `missing-union-attribute` and
  2 `lost-keyword` sites and stop ignoring both rules (#224)
- Contracts build: compile on Node 24 (npm 11; Node 20 reached EOL April 2026),
  `"engines": {"node": ">= 24.0.0"}`, `npm ci` from the lockfile (#220)
- fleet: apply the shared `gh-actions` aspect rollout (#231)

## Finalization (one commit on the fix branch)

- bump `26.11.1.dev1` → `26.11.1` in `pyproject.toml` **and**
  `src/xbr/_version.py`
- changelog: rename `Unreleased` → `26.11.1` (it covers #217/#220 — **add the
  missing #223/#224/#231**)
- `docs/releases.rst`: new `26.11.1` entry

## Dependency floors

Current: `autobahn>=26.6.2`, `txaio>=25.12.2`, `zlmdb>=26.6.1`.
**Recommendation: keep as-is** (permissive, no new need this cycle); crossbar
pins the coordinated 26.11.1 floor. Bump only if you want xbr 26.11.1 to pair
explicitly with the fresh group releases (`autobahn>=26.11.2`, `zlmdb>=26.11.1`).

## After merge

Tag `v26.11.1` → CI → PyPI gate → publish; `bump-next`. Then crossbar: bump all
group floors to the fresh 26.11.1 releases, re-validate locally, release last.

Note: This issue was drafted with AI assistance (Claude Code).

---

## Comments at freeze (0)

