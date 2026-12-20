"""Modül bazlı branch coverage eşiği.

Toplam coverage eşiği (pyproject.toml fail_under) tek bir modülün düşük
kapsamını gizleyebilir. Bu betik her kaynak dosyanın yüzdesini ayrı kontrol
eder. Kullanım: coverage json -o coverage.json && python scripts/check_module_coverage.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

MIN_PERCENT = 70.0
REPORT = Path("coverage.json")


def main() -> int:
    data = json.loads(REPORT.read_text(encoding="utf-8"))
    failures: list[str] = []
    for name, info in sorted(data["files"].items()):
        summary = info["summary"]
        if summary["num_statements"] == 0:
            continue
        pct = summary["percent_covered"]
        if pct < MIN_PERCENT:
            failures.append(f"{name}: {pct:.1f}% < {MIN_PERCENT:.0f}%")
    if failures:
        print("Modül bazlı coverage eşiği aşılmadı:")
        print("\n".join(f"  - {line}" for line in failures))
        return 1
    print(f"Tüm modüller en az %{MIN_PERCENT:.0f} coverage ile geçti.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
