Issue:    crossbario/wamp-xbr#238
Title:    Make NumPy an optional dependency so xbr imports and installs on PyPy 3.12
URL:      https://github.com/crossbario/wamp-xbr/issues/238
State:    OPEN at freeze
Author:   @oberstet
Updated:  2026-12-09T03:59:21Z
Comments: 0
Frozen:   2026-12-09T04:00:05Z by `just new-branch`
SHA-256:  e401ff694b68e2b0a9ee7432bf3e011e6b9016bb03d0984dc978e2ad7a9a8c03 (of everything below the line)

---


## Motivation

xbr sits on Crossbar.io's **core node-startup path**: every node (including the
community/standalone router) loads its node key via
`xbr._secmod.SecurityModuleMemory` in `Node.load_keys()` — *"the first function
called after the Node has been instantiated"*. So crossbar cannot start without
`xbr` being importable, and cannot be installed where `xbr` cannot be installed.

Today xbr **hard-requires NumPy** (`pyproject.toml:75 numpy>=1.21.0`), and NumPy
has **no PyPy 3.12 wheel** and
[will not get one](https://github.com/numpy/numpy/issues/33613) ("PyPy is not a
supported tier-2 platform and will not get wheels on PyPI"). This blocks the
fleet-wide PyPy 3.12 move for crossbar (crossbario/crossbar#2429) at the install
step: `pip install crossbar` pulls `xbr` → pulls `numpy` → fails on PyPy.

This mirrors the change already landed for the rest of the stack:
crossbario/zlmdb#224 (NumPy optional) and crossbario/cfxdb#161 (NumPy explicit).
Tracked by crossbario/autobahn-crossbar-fleet#37.

## Where xbr actually uses NumPy (verified)

NumPy use in xbr is **`np.datetime64` only** — zero array math — and it is
confined to **config/CLI/GUI** modules, none of which are on the import path
that crossbar's router needs:

- `src/xbr/_config.py` — `import numpy as np` (:39); eager **def-level**
  parameter annotations `Optional[np.datetime64]` (:104-105) that evaluate at
  import; runtime `np.datetime64(v, "ns")` (:222, :227).
- `src/xbr/_gui.py`, `src/xbr/_cli.py` — NumPy, but **not imported by
  `xbr/__init__.py`** (only loaded via CLI/GUI entry points).

Confirmed **NumPy-free** (and thus importable on PyPy once `import numpy` is no
longer forced):

- `src/xbr/_secmod.py` — the node security module. Imports only
  nacl / eth_account / py_eth_sig_utils / autobahn. **No numpy, no zlmdb.**
- `src/xbr/_schema.py` — `FbsObject` / `FbsRepository` / `FbsSchema` etc. Zero
  numpy; pulls `zlmdb.flatbuffers.reflection` only (NumPy-free as of zlmdb
  26.12.1, #224).
- `src/xbr/_eip712_*` — the EIP712 certificate / authority-certificate /
  certificate-chain machinery crossbar's cryptosign trustroots auth uses.

## The subtlety — one big `try/except` currently kills the *whole* API

`xbr/__init__.py` wraps its entire public API (lines ~42-486) in a single
`try: … except (ImportError, FileNotFoundError): HAS_XBR = False`. Because
`from xbr._config import …` (:151) is inside that block and `_config` imports
numpy, a missing NumPy makes the import of `_config` raise, which trips the
**one** except and sets `HAS_XBR = False` — wiping out *every* public name,
including the NumPy-free ones crossbar needs (`SecurityModuleMemory`,
`FbsObject`, `EIP712AuthorityCertificate`, `parse_certificate_chain`, …).

So "make NumPy optional" here is **not** just a `pyproject` edit — the import
structure must keep the NumPy-free core API available when NumPy is absent,
disabling only the NumPy-dependent (`_config` datetime64) surface.

## Proposed change

1. **pyproject**: move `numpy` out of `[project].dependencies` into an optional
   extra, matching the fleet floor:
   ```toml
   [project.optional-dependencies]
   numpy = ["numpy>=1.24.1"]
   ```
   Keep it in `dev` so the full suite still runs. Also bump `zlmdb>=26.12.1`
   (NumPy-optional; makes `xbr._schema`'s `zlmdb.flatbuffers` import NumPy-free).

2. **`_config.py`**: make it import NumPy-free — bind `np` to a raising proxy
   (`NumpyRequiredForThisFeature`, as zlmdb#224) when NumPy is absent, and stop
   the def-level annotations from evaluating at import (`from __future__ import
   annotations`, or quote them). The `datetime64` code paths then raise a clear,
   actionable error ("install xbr[numpy]") only if actually used.

3. **`xbr/__init__.py`**: ensure a missing NumPy disables only the NumPy
   surface, not `HAS_XBR` — e.g. move/guard the `_config` (and any other
   NumPy-touching) imports so the NumPy-free core API stays exported with
   `HAS_XBR = True`.

4. **Fleet floor**: `requires-python >= 3.12`; classifiers `-3.11 +3.15`; ruff
   `target-version = "py312"`; bump version to `26.12.1.dev1`. (Mirrors
   autobahn-python #1963 / zlmdb #221 / cfxdb #161.)

## Acceptance criteria

- With NumPy **absent** (e.g. PyPy 3.12): `import xbr` succeeds with
  `HAS_XBR = True`; `from xbr._secmod import SecurityModuleMemory`,
  `from xbr._schema import FbsObject`, and the `xbr._eip712_*` cert API all
  import and work; using a `_config` `datetime64` feature raises the clear
  `install xbr[numpy]` error (not a bare `ImportError`, not a silent failure).
- `pip install xbr` succeeds on PyPy 3.12 (NumPy not pulled).
- `pip install xbr[numpy]` on CPython reproduces today's full behaviour; the
  existing suite passes.
- A standalone Crossbar.io node can `load_keys()` (node security module) with
  NumPy absent — the prerequisite for crossbario/crossbar#2429.

## References

- crossbario/crossbar#2429 (crossbar PyPy community router — this unblocks it),
  crossbario/zlmdb#224 (zlmdb NumPy optional), crossbario/cfxdb#161 (cfxdb
  explicit NumPy), crossbario/autobahn-crossbar-fleet#37 (fleet propagation),
  numpy/numpy#33613 (NumPy PyPy wheels not planned).

---

## Comments at freeze (0)

