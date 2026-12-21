"""Kullanımdan kaldırıldı: mekanik_hesap.gaz kullanın.

Bu paket 0.3 sürümünde kaldırılacaktır. İçe aktarıldığında DeprecationWarning üretir.
"""

import warnings

from mekanik_hesap.gaz import *  # noqa: F401,F403

warnings.warn(
    "mekanik_hesap.gas kullanımdan kaldırıldı; mekanik_hesap.gaz kullanın",
    DeprecationWarning,
    stacklevel=2,
)
