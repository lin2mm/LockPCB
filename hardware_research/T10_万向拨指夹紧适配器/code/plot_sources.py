"""Render counts of listed source records by source_type; this is inventory, not evidence quality."""
import csv
from collections import Counter
from pathlib import Path
root=Path(__file__).parent.parent
with (root/'sources.csv').open(newline='') as f: rows=list(csv.DictReader(f))
counts=Counter(r['source_type'] for r in rows)
W,H=900,100+36*max(1,len(counts)); maxv=max(counts.values(),default=1)
parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="100%" height="100%" fill="white"/>', '<text x="24" y="30" font-family="sans-serif" font-size="18">Source inventory by source type — not evidence strength</text>']
for i,(label,n) in enumerate(sorted(counts.items())):
 y=60+i*36; width=600*n/maxv
 safe=label.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
 parts += [f'<text x="24" y="{y+16}" font-family="sans-serif" font-size="13">{safe}</text>',f'<rect x="270" y="{y}" width="{width:.1f}" height="22" fill="#2563eb"/>',f'<text x="{280+width:.1f}" y="{y+16}" font-family="sans-serif" font-size="13">{n}</text>']
parts.append('</svg>')
out=root/'figures'/'source_inventory.svg'; out.write_text('\n'.join(parts)); print(out)
