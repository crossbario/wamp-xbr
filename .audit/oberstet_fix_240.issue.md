Issue:    crossbario/wamp-xbr#240
Title:    Make xbr pip-installable from a git checkout: commit the compiled contract ABIs
URL:      https://github.com/crossbario/wamp-xbr/issues/240
State:    OPEN at freeze
Author:   @oberstet
Updated:  2026-12-15T07:09:10Z
Comments: 0
Frozen:   2026-12-15T07:10:12Z by `just new-branch`
SHA-256:  d85545c6cb436fea3e45e14942e9d9710bbee213362a0f592697affc9d2de906 (of everything below the line)

---

## Problem

`wamp-xbr` cannot be installed from a plain git checkout / sdist:

```
FileNotFoundError: Forced include not found: .../build/contracts
error: metadata-generation-failed
```

The wheel build force-includes the truffle-compiled Solidity ABIs:

```toml
[tool.hatch.build.targets.wheel.force-include]
"build/contracts" = "xbr/abi"
"contracts"       = "xbr/contract"
```

but `build/` is git-ignored (`.gitignore` line 3: `build`), so `build/contracts/*.json` only exist
after a local `just compile-contracts` (which pulls a full Node/Truffle/solc toolchain via
`install-node-tools`). A fresh `pip install "xbr @ git+https://github.com/crossbario/wamp-xbr@master"`
therefore fails.

## Why it matters now

The fleet is moving crossbar's (and other downstream) CI to install the WAMP siblings from their
GitHub **master** heads during a release train (mode (ii), crossbario/crossbar#2433), because a
from-PyPI install can't resolve the in-flight 26.12.1 floors until publish. The other four siblings
(txaio, autobahn, zlmdb, cfxdb) build cleanly from git; **xbr is the only one that doesn't**,
because of the uncommitted compiled ABIs. Committing the ABIs makes xbr a normal
pip-installable-from-git package like the rest, and makes the whole fleet's source-install uniform.

The ABIs are already treated as a shared, distributable artifact — the Makefile copies
`build/contracts/*.json` into `autobahn-python` and `autobahn-js` — so committing them in xbr is
consistent with how they are already used.

## Proposed change

- [ ] Commit the compiled contract ABIs so a git checkout can build the wheel without a Solidity
      toolchain. Un-ignore the ABI JSONs (narrow the `build` ignore, or move the committed ABIs to
      a non-`build/` committed path and repoint the `force-include` at it).
- [ ] Keep `compile-contracts` as the regeneration path (Truffle remains the source of truth).
- [ ] Add a CI check that the committed ABIs match a fresh `compile-contracts` (fail if they drift),
      so the committed artifacts can't silently rot against the `.sol` sources.

### Sub-decision: full truffle artifacts vs. slimmed ABI-only

The current `build/contracts/*.json` are **full truffle artifacts (~15 MB total; `XBRTypes.json`
alone is 2.2 MB)** — they carry `bytecode`, `deployedBytecode` and `ast` in addition to `abi`. Two
options:

- **(a) Commit the full artifacts** — simplest, zero risk to any consumer that reads bytecode (e.g.
  deployment tooling), but ~15 MB of generated data in git with noisy diffs on every recompile
  (bytecode/AST change with the compiler version).
- **(b) Commit slimmed, ABI-only JSONs** — much smaller and stable (change only on interface
  changes), but requires an extraction step and verifying that nothing in xbr/autobahn/autobahn-js
  actually needs `bytecode`/`ast` at runtime.

Recommend starting with **(a)** (safe, unblocks immediately) and treating **(b)** as an optional
follow-up once consumer needs are confirmed.

## Out of scope
- No change to the contract sources or the Truffle compile path.
- The downstream CI change that consumes this is crossbar#2433 (and the fleet-wide lift to
  wamp-cicd).

---

## Comments at freeze (0)

