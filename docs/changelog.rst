Changelog
=========

This document contains a reverse-chronological list of changes to wamp-xbr.

.. note::

    For detailed release information including artifacts,
    see :doc:`releases`.

26.12.1 (2026-12-23)
--------------------

**Other**

* **NumPy is now an optional dependency.** It is used only for ``numpy.datetime64`` timestamp handling in the xbr config, CLI and GUI tooling (``xbr._config`` / ``xbr._cli`` / ``xbr._gui``); the core xbr API — the node security module (``xbr._secmod``), the FlatBuffers schema reflection (``xbr._schema``) and the EIP712 certificate machinery (``xbr._eip712_*``) — is NumPy-free. Install NumPy support with ``pip install xbr[numpy]``; without it, ``np`` is a proxy that raises a clear ``NumpyRequiredForThisFeature`` when a ``datetime64`` feature is actually used. This lets ``import xbr`` and the core API work on **PyPy 3.12**, for which no released NumPy ships a wheel (`numpy/numpy#33613 <https://github.com/numpy/numpy/issues/33613>`_) — in particular it unblocks a Crossbar.io node loading its node key (``xbr._secmod.SecurityModuleMemory``) NumPy-free, the prerequisite for the crossbar community router on PyPy (`crossbar#2429 <https://github.com/crossbario/crossbar/issues/2429>`_) (`#238 <https://github.com/crossbario/wamp-xbr/issues/238>`_)
* Runtime support moves to **Python 3.12+**: drop CPython 3.11, add **CPython 3.15**. ``requires-python`` is now ``>=3.12`` and the trove classifiers, ruff ``target-version``, the ``justfile`` environments (``ENVS``) and the CI test matrix build and test ``cpy312``/``cpy313``/``cpy314``/``cpy315``. The last xbr release supporting CPython 3.11 is the 26.11.x line. Part of the stack-wide Python 3.12 + CPython 3.15 propagation (`fleet#37 <https://github.com/crossbario/autobahn-crossbar-fleet/issues/37>`_; mirrors autobahn-python #1963, zlmdb #221 and cfxdb #161) (`#238 <https://github.com/crossbario/wamp-xbr/issues/238>`_)
* **PyPy 3.12** (PyPy 8.0, ``pp80``) replaces PyPy 3.11 in the CI test matrix. xbr installs there without NumPy, and the tests that need NumPy are skipped (`#238 <https://github.com/crossbario/wamp-xbr/issues/238>`_)
* The compiled contract ABIs are now committed to the repository, so xbr installs directly from a git checkout, without Node.js and a contract compile step (`#240 <https://github.com/crossbario/wamp-xbr/issues/240>`_)
* CI installs txaio, autobahn and zlmdb from their GitHub ``master``, so that xbr can be tested during a coordinated release, before those packages are on PyPI (`#240 <https://github.com/crossbario/wamp-xbr/issues/240>`_)
* Release 26.12.1: changelog, release notes and version (`#243 <https://github.com/crossbario/wamp-xbr/issues/243>`_)

**Dependencies**

* Moved ``numpy`` out of the hard dependencies into an optional ``numpy`` extra (floor ``numpy>=1.24.1``; kept in ``dev`` so the full suite still runs). Bumped ``zlmdb>=26.12.1.dev0`` (NumPy-optional, crossbario/zlmdb#224; the ``.dev0`` floor also accepts development builds), so importing ``xbr._schema`` (hence ``import xbr``) no longer forces NumPy (`#238 <https://github.com/crossbario/wamp-xbr/issues/238>`_)

26.11.1 (2026-11-30)
--------------------

**Build & CI/CD**

* ``just check-typing`` passes again with ty 0.0.98 and later: ty 0.0.97 renamed the rule ``unresolved-import`` to ``import-not-found``, and since 0.0.98 the old name in the ``--ignore`` list is reported as ``renamed-rule``, which failed the check (`#217 <https://github.com/crossbario/wamp-xbr/issues/217>`_)
* Compile the contracts on Node 24 (npm 11) instead of Node 20, which reached its end of life in April 2026, and declare ``"engines": {"node": ">= 24.0.0"}`` in ``package.json``. ``just install-node-tools`` now runs ``npm ci`` when ``package-lock.json`` exists, so it installs exactly the locked tree and fails when ``package.json`` and the lockfile disagree, instead of rewriting the lockfile; ``package-lock.json`` is regenerated to match ``package.json`` (``25.12.2``). Node 24 rather than 22, because npm 10 refuses the lockfile in ``npm ci`` with ``EBADPLATFORM``: ganache (via truffle) leaves a darwin-only ``fsevents`` entry from its bundled shrinkwrap in it (`#220 <https://github.com/crossbario/wamp-xbr/issues/220>`_)
* Type-checking: fixed the 83 ``missing-union-attribute`` and 2 ``lost-keyword-for-regular-parameter`` sites in ``src/xbr/`` and now enforce both ``ty`` rules in ``just check-typing`` instead of ignoring them (`#224 <https://github.com/crossbario/wamp-xbr/issues/224>`_)
* ``just check-typing`` tracks ``ty``'s renamed diagnostic rule names so the typing gate keeps passing as the checker evolves, and reports a renamed rule as an error after the diagnostics it affects, so a silently-reactivated rule cannot pass unnoticed: ty 0.0.100's renames, plus — surfaced when the coordinated-release CI floated to ty 0.0.111 — ``call-non-callable`` → ``not-callable``, ``invalid-return-type`` → ``invalid-explicit-return`` and ``empty-body`` → ``invalid-implicit-return-in-function-with-stub-body``; ty 0.0.111's new ``missing-module-member`` (on dynamically-provided imports such as ``txaio.make_logger`` / ``txaio.time_ns`` and the conditional ``web3.middleware.geth_poa_middleware``) and ``invalid-generator-return-type`` (``inlineCallbacks`` generators annotated ``-> Deferred``) diagnostics are ignored alongside the existing import/attribute and return-type rules (`#223 <https://github.com/crossbario/wamp-xbr/issues/223>`_)
* Apply the fleet's shared ``gh-actions`` aspect rollout (``20261111-gh-actions``) (`#231 <https://github.com/crossbario/wamp-xbr/issues/231>`_)

26.10.1 (2026-10-19)
--------------------

**Dependencies**

* Require ``bitarray >= 3.12.1``: bitarray 3.12.0 uses ``Py_ISSPACE``, which PyPy 3.11 (PyPy 7.3) does not provide, so ``from bitarray import util``, and with it ``eth_account``, ``web3`` and xbr's XBR features, failed to import on PyPy (ilanschnell/bitarray#257) (`#209 <https://github.com/crossbario/wamp-xbr/issues/209>`_)

**Build & CI/CD**

* Run the test suite on PyPy 3.11 too (xbr was never tested on PyPy), and add import smoke tests (``xbr/test/test_xbr_imports.py``) that import bitarray, ``eth_abi``, ``eth_account`` and ``web3`` directly, require ``HAS_XBR``, and check every name crossbar imports from xbr. ``xbr/__init__.py`` turns an ``ImportError`` into ``HAS_XBR = False``, so a broken dependency made the suite pass by skipping instead of failing (`#209 <https://github.com/crossbario/wamp-xbr/issues/209>`_)
* Apply the fleet's shared ``python-package`` and ``way-a`` aspects (generated ``aspects.toml``, house MIT headers on the test modules that lacked them), and bump ``.cicd`` (wamp-cicd) to ``027f339`` (`#193 <https://github.com/crossbario/wamp-xbr/issues/193>`_, `#197 <https://github.com/crossbario/wamp-xbr/issues/197>`_, `#199 <https://github.com/crossbario/wamp-xbr/issues/199>`_, `#205 <https://github.com/crossbario/wamp-xbr/issues/205>`_, `#207 <https://github.com/crossbario/wamp-xbr/issues/207>`_, `#214 <https://github.com/crossbario/wamp-xbr/issues/214>`_)
* First release from ``crossbario/wamp-xbr``: the repository moved from ``wamp-proto/wamp-xbr`` (`#191 <https://github.com/crossbario/wamp-xbr/issues/191>`_)

**Other**

* Adopt the contribution workflow shared by all WAMP projects: ``CONTRIBUTING.md``, the pull request template and ``.audit/README.md`` are deployed byte-identically from wamp-cicd (GitHub issue first, red → green tests, AI-assistance disclosure) and kept in sync by a CI drift check; project-specific notes moved to a new ``DEVELOPMENT.md``. ``.cicd`` and ``.ai`` are pinned to the same commits across the WAMP fleet, and the shared workflow recipes (``just where``, ``new-branch``, ``publish``, ``land``) are imported; the release meta-recipe ``publish`` is renamed ``publish-release`` (#186)

26.6.1 (2026-06-19)
-------------------

**Dependencies**

* Require ``autobahn >= 26.6.2`` and ``zlmdb >= 26.6.1`` for the coordinated WAMP 26.6.1 release. xbr uses ``zlmdb.flatbuffers.reflection`` together with autobahn, so it needs the FlatBuffers-compatible pair (autobahn synced to FlatBuffers v25.12.19 at 26.6.1). The autobahn floor is ``26.6.2`` specifically because ``import xbr`` pulls in ``autobahn.wamp.cryptosign``, whose import was broken on CPython 3.11/3.12/3.13 in autobahn 26.6.1 (autobahn #1878). ``txaio`` is left at its existing permissive floor (`#176 <https://github.com/crossbario/wamp-xbr/issues/176>`_)

**Build & CI/CD**

* Bump the shared ``wamp-ai`` (→ ``4669dc8``) and ``wamp-cicd`` (→ ``f77ca2b``) Git submodules to match the rest of the WAMP project group; the ``wamp-cicd`` bump carries the GHSA-6658 shell-injection hardening in the shared ``identifiers.yml`` reusable workflow (`#176 <https://github.com/crossbario/wamp-xbr/issues/176>`_)
* Converge the GitHub Discussions release announcement onto a single mechanism, matching autobahn-python / txaio / cfxdb: the ``release-post-comment.yml`` workflow now resolves the ``ci-cd`` Discussions category **by name** (case-insensitive) and posts for both nightly and stable releases, and the redundant ``softprops`` ``discussion_category_name`` was removed from the release steps so a release posts exactly one announcement (`#176 <https://github.com/crossbario/wamp-xbr/issues/176>`_)
* Fix the ``ty`` type-checker config for current ty: rename the removed rule ``non-subscriptable`` → ``not-subscriptable`` (an unknown ``--ignore`` rule is a fatal error) and ignore ``possibly-missing-submodule`` (a false positive from zlmdb's dynamic FlatBuffers re-exports) (`#176 <https://github.com/crossbario/wamp-xbr/issues/176>`_)
* Remove the obsolete ``.github/workflows/deploy.yml.orig`` attic file (`#176 <https://github.com/crossbario/wamp-xbr/issues/176>`_)

25.12.2 (2025-12-17)
--------------------

**New**

* Added comprehensive smoke tests for wheel and sdist installation verification (#168)
* Added ``test-wheel-install`` and ``test-sdist-install`` recipes for CI verification
* Added Python 3.14 support to test matrix and classifiers

**Fix**

* Fixed wheel missing ``xbr/abi/`` directory with compiled Solidity ABIs (#168)
* Fixed yapf import for Python 3.13+ compatibility (lib2to3 was removed)
* Fixed CI to verify final built wheel in clean, separate venv (#168)

**Other**

* Updated zlmdb dependency to >=25.12.3 (fixes FlatBuffers reflection imports)
* Added verify job to main.yml workflow for distribution testing

25.12.1 (2025-12-16)
--------------------

**New**

* Modernized build system: migrated from setup.py to pyproject.toml with hatch backend
* Added comprehensive just recipes for development workflow (create, install-dev, check, test, docs, dist)
* Added uv for fast Python environment management
* Added ruff for code formatting and linting (replaces flake8/black)
* Added ty (Astral) for type checking
* Added Sphinx documentation with MyST Markdown support and furo theme
* Added sphinx-autoapi for automatic API documentation generation
* Modernized CI/CD workflows with chain-of-custody verification using wamp-cicd reusable actions

**Fix**

* Fixed import sorting (I001) errors across source files
* Fixed documentation build configuration for Read the Docs
* Fixed release.yml workflow check-release-fileset parameters (wheel was missing from releases)
* Aligned justfile download-github-release recipe with autobahn-python/zlmdb/cfxdb
* Synced package.json version with pyproject.toml (was 21.4.1)

**Other**

* Updated dependencies: autobahn>=25.12.2, txaio>=25.12.2, zlmdb>=25.12.2
* Rewrote download-github-release recipe to use curl (no gh auth required)
* Added Python 3.11, 3.12, 3.13 support in CI
* Dropped Python 3.9, 3.10 support (minimum is now Python 3.11)

..
    Format for entries:

    vX.Y.Z (YYYY-MM-DD)
    -------------------

    **New**

    * Description of new feature (#issue)

    **Fix**

    * Description of bug fix (#issue)

    **Other**

    * Description of other changes (#issue)
