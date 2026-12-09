# Development

Notes specific to **WAMP-XBR**: development setup, running the tests, and supported runtimes. The
contribution workflow shared by all WAMP projects — GitHub issue first, red → green tests, and the
AI-assistance disclosure — is in [CONTRIBUTING.md](CONTRIBUTING.md).

## Reporting bugs

In addition to what CONTRIBUTING.md asks for, please include:

- the xbr version: `python -c "import xbr; print(xbr.__version__)"`
- Ethereum network details, if relevant

## Development setup

Development is driven by [`just`](https://github.com/casey/just) and [`uv`](https://github.com/astral-sh/uv);
run `just` to list all recipes. Every recipe takes the name of a managed virtual environment:
`cpy315`, `cpy314`, `cpy313`, `cpy312` (CPython). PyPy (`pypy312`) is mapped but
not in the default matrix yet — see the note under "Supported runtimes" below.

```bash
git clone https://github.com/wamp-proto/wamp-xbr.git
cd wamp-xbr
git submodule update --init --recursive
just create cpy314
just install-dev cpy314
```

## Running the tests

```bash
just test cpy314            # the test suite
just test pypy312           # the same on PyPy (see note below)
just check cpy314           # formatting, typing and the other checks
```

**Supported runtimes:** CPython 3.12–3.15. As of 26.12.1 NumPy is an optional
dependency (#238), so `import xbr` and the core API (`xbr._secmod`,
`xbr._schema`, `xbr._eip712_*`) work NumPy-free — the groundwork for PyPy 3.12.
Whether a `pypy312` leg is in the default matrix depends on the rest of the XBR
dependency stack (web3, eth-account, bitarray, …) shipping PyPy 3.12 wheels; the
`_get-spec` mapping keeps `pypy312` so `just test pypy312` can be run manually.
See [fleet#37](https://github.com/crossbario/autobahn-crossbar-fleet/issues/37).

## Code style

`ruff` enforces formatting and linting (`just check-format cpy314`); the line length is 119. Add
docstrings for public APIs, and type hints for new code (`just check-typing cpy314`).

## Documentation

The documentation is reStructuredText, built with Sphinx: `just docs cpy314`.
