Issue:    crossbario/wamp-xbr#243
Title:    Release xbr 26.12.1 (coordinated WAMP fleet release)
URL:      https://github.com/crossbario/wamp-xbr/issues/243
State:    OPEN at freeze
Author:   @oberstet
Updated:  2026-12-23T19:52:37Z
Comments: 0
Frozen:   2026-12-23T19:54:21Z by `just new-branch`
SHA-256:  3b5512e850091ede9d1edb3effd1f08fd6d3d5dc8539d48d33e050b372c4bc02 (of everything below the line)

---


## Summary

Cut the stable release **xbr 26.12.1**, part of the coordinated WAMP 26.12.1 release
train (``txaio`` -> ``autobahn`` -> ``zlmdb`` -> {``cfxdb``, ``xbr``} -> ``crossbar``).
``master`` is at ``26.12.1.dev1`` with all planned work merged.

**Precondition (met):** txaio, autobahn and zlmdb 26.12.1 are live on PyPI. ``cfxdb`` and
``xbr`` do not depend on each other and can be released in any order.

## Release content (since 26.11.1)

- **NumPy is optional** (#238): only the ``datetime64`` handling in the config, CLI and GUI
  tools needs it. Install it with ``pip install xbr[numpy]``
- **⚠ Python 3.12 is the minimum** (#238): CPython 3.11 is dropped, CPython 3.15 is added
- **PyPy 3.12** is in the test matrix, without NumPy (#238)
- The compiled contract ABIs are committed, so xbr installs from a git checkout (#240)


**⚠ Upgrade note:** ``pip install xbr`` no longer installs NumPy. Applications that use the
config, CLI or GUI tools with timestamps should install ``xbr[numpy]``.

## Finalization work (this issue)

- [ ] **Version**: ``26.12.1`` in ``pyproject.toml`` and ``src/xbr/_version.py``
- [ ] **Changelog** (``docs/changelog.rst``), ``26.12.1`` section:
  - add the missing entries for #240 and for PyPy 3.12 in the test matrix (#238)
  - correct the zlmdb floor: it is ``zlmdb>=26.12.1.dev0``, not ``zlmdb>=26.12.1``
  - add the release date and the closing "Release 26.12.1" bullet
- [ ] **Release notes** (``docs/releases.rst``): add the ``26.12.1`` section
- [ ] **Check against PyPI**: CI installs txaio, autobahn and zlmdb from their GitHub
  ``master`` (#240), so also run the test suite and the wheel and sdist smoke tests with the
  released 26.12.1 packages

No dependency floor changes.

## Maintainer steps

- [ ] Review and land the branch
- [ ] Tag ``v26.12.1`` on ``master`` and push the tag
- [ ] Approve the ``pypi`` environment gate (Trusted Publishing with provenance)
- [ ] Verify the release on PyPI in a clean venv, then bump ``master`` to the next
  development version

## References

- txaio release: crossbario/txaio#267
- autobahn release: crossbario/autobahn-python#2112
- zlmdb release: crossbario/zlmdb#228

---

_Note: This issue was drafted with AI assistance (Claude Code)._

---

## Comments at freeze (0)

