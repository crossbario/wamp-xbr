###############################################################################
#
# The MIT License (MIT)
#
# Copyright (c) typedef int GmbH
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in
# all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
# THE SOFTWARE.
#
###############################################################################
"""Verify that xbr imports and its core API works without NumPy installed
(crossbario/wamp-xbr#238).

NumPy is an optional dependency: it is only used for the ``numpy.datetime64``
timestamp handling in the xbr config/CLI/GUI tooling. ``import xbr`` must still
succeed with ``HAS_XBR = True``, and the NumPy-free core API -- the node
security module (``xbr._secmod``), the FlatBuffers schema reflection
(``xbr._schema``) and the EIP712 certificate machinery (``xbr._eip712_*``,
re-exported at top level) -- must import and be usable. Using a ``datetime64``
feature without NumPy must raise a clear ``NumpyRequiredForThisFeature``.

This is the prerequisite for a Crossbar.io node loading its node key
(``xbr._secmod.SecurityModuleMemory``) on PyPy 3.12, where no released NumPy
ships a wheel (crossbario/crossbar#2429).

The check runs in a child interpreter where NumPy is made un-findable (by
wrapping ``importlib.machinery.PathFinder.find_spec``), so it is meaningful even
though the test environment itself has NumPy installed.
"""

import subprocess
import sys
import textwrap


def test_xbr_usable_without_numpy():
    code = textwrap.dedent(
        """
        import importlib.machinery as _machinery

        # Make NumPy un-findable, exactly as if it were not installed.
        _orig_find_spec = _machinery.PathFinder.find_spec

        def _no_numpy(name, path=None, target=None):
            if name.split(".")[0] == "numpy":
                return None
            return _orig_find_spec(name, path, target)

        _machinery.PathFinder.find_spec = _no_numpy

        # xbr imports fine and detected the absence of NumPy.
        import xbr
        assert xbr.HAS_XBR is True, "HAS_XBR must stay True without NumPy"

        from xbr._numpy import HAS_NUMPY, np, NumpyRequiredForThisFeature
        assert HAS_NUMPY is False, HAS_NUMPY

        # The NumPy-free core API is importable via submodules ...
        from xbr._secmod import SecurityModuleMemory, EthereumKey  # noqa: F401
        from xbr._schema import FbsObject, FbsRepository, FbsSchema  # noqa: F401
        from xbr._eip712_certificate_chain import parse_certificate_chain  # noqa: F401
        from xbr._eip712_authority_certificate import EIP712AuthorityCertificate  # noqa: F401

        # ... and re-exported at the top level (what crossbar imports).
        assert xbr.SecurityModuleMemory is SecurityModuleMemory
        assert xbr.FbsObject is FbsObject
        assert xbr.EIP712AuthorityCertificate is EIP712AuthorityCertificate
        assert xbr.parse_certificate_chain is parse_certificate_chain

        # NumPy datetime64 support is feature-gated: a clear error, not NameError.
        try:
            np.datetime64
        except NumpyRequiredForThisFeature:
            pass
        else:
            raise AssertionError("expected NumpyRequiredForThisFeature")

        print("OK-NO-NUMPY")
        """
    )
    res = subprocess.run(
        [sys.executable, "-c", code],
        capture_output=True,
        text=True,
    )
    assert res.returncode == 0, "child failed:\n" + res.stdout + res.stderr
    assert "OK-NO-NUMPY" in res.stdout, res.stdout
