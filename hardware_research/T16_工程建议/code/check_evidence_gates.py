"""T16: check cited validation gates are explicit and not marked completed."""
from pathlib import Path
s=(Path(__file__).parents[1]/"README.md").read_text(encoding="utf-8")
for phrase in ("P0","待验证","不构成器件批准","不声称普遍兼容"):
    assert phrase in s, phrase
print("engineering recommendations retain open-gate caveats")
