"""Kullanimdan kaldirildi: mekanik_hesap.gaz kullanin.

Bu paket 0.3 surumunde kaldirilacaktir. Import edildiginde DeprecationWarning uretir.
"""

import warnings

from mekanik_hesap.gaz import *  # noqa: F401,F403

warnings.warn(
    "mekanik_hesap.gas kullanimdan kaldirildi; mekanik_hesap.gaz kullanin",
    DeprecationWarning,
    stacklevel=2,
)
