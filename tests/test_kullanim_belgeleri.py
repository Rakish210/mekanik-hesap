"""docs/kullanim.md icindeki ornekler gercek kodla dogrulanir."""

from __future__ import annotations

import doctest
from pathlib import Path

import pytest

KULLANIM = Path(__file__).resolve().parent.parent / "docs" / "kullanim.md"


def test_kullanim_ornekleri_calisir() -> None:
    sonuc = doctest.testfile(
        str(KULLANIM), module_relative=False, optionflags=doctest.ELLIPSIS
    )
    assert sonuc.attempted > 0
    assert sonuc.failed == 0


@pytest.mark.parametrize("dosya", ["DIL.md", "kullanim.md"])
def test_belge_dosyasi_var(dosya: str) -> None:
    assert (KULLANIM.parent / dosya).is_file()
