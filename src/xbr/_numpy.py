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

"""
Optional NumPy support for xbr.

NumPy is only needed for the ``numpy.datetime64`` timestamp handling in the xbr
**config, CLI and GUI tooling** (``xbr._config`` / ``xbr._cli`` / ``xbr._gui``):
verification-action timestamps in a profile, and member/market/actor timestamps
in the command-line and UI helpers. The **core** xbr API is NumPy-free: the node
security module (``xbr._secmod``), the FlatBuffers schema reflection
(``xbr._schema``) and the EIP712 certificate machinery (``xbr._eip712_*``).

NumPy has no PyPy 3.12 wheel and will not get one (numpy/numpy#33613), so it is
an **optional** dependency here (install with ``pip install xbr[numpy]``). When
NumPy is not installed, :data:`np` is bound to a proxy that raises a clear,
actionable :class:`NumpyRequiredForThisFeature` on any attribute access, so the
``datetime64`` code paths fail with guidance instead of an opaque ``NameError``,
while ``import xbr`` and the NumPy-free core API keep working on PyPy.

See crossbario/wamp-xbr#238 and crossbario/zlmdb#224.
"""


class NumpyRequiredForThisFeature(RuntimeError):
    """
    Raised when an xbr feature that requires NumPy (``numpy.datetime64`` timestamp
    handling in the xbr config/CLI/GUI tooling) is used without NumPy installed.
    """


try:
    import numpy as np  # noqa: F401

    HAS_NUMPY = True
except ImportError:
    HAS_NUMPY = False

    class _NumPyRequired:
        """
        Placeholder bound to ``np`` when NumPy is not installed: any attribute
        access raises :class:`NumpyRequiredForThisFeature` with install guidance.
        """

        def __getattr__(self, name):
            raise NumpyRequiredForThisFeature(
                "NumPy is required for this xbr feature (numpy.datetime64 timestamp handling in the "
                "xbr config/CLI/GUI tooling); install it with: pip install xbr[numpy]"
            )

    np = _NumPyRequired()


__all__ = ("np", "HAS_NUMPY", "NumpyRequiredForThisFeature")
