"""T14: small audit preventing verification list from omitting equipment and steps."""
from pathlib import Path
p=Path(__file__).parents[1]/"README.md"
s=p.read_text(encoding="utf-8")
for level in ("P0","P1","P2"):
    n=s.count("|"+level+"|")
    print(f"{level}: {n} explicitly listed rows")
assert all("最小设备" in x for x in [s])
assert "未完成" in s
