import csv
from pathlib import Path
from collections import Counter
root=Path(__file__).parent.parent
with (root/'sources.csv').open(newline='') as f: rows=list(csv.DictReader(f))
counts=Counter(r['source_type'] for r in rows)
height=90+34*len(counts); out=['<svg xmlns="http://www.w3.org/2000/svg" width="850" height="%d">'%height,'<rect width="100%" height="100%" fill="white"/>','<text x="20" y="28" font-family="sans-serif" font-size="18">T12 cited-source inventory (count, not evidence quality)</text>']
for i,(k,v) in enumerate(sorted(counts.items())):
    y=58+i*34; label=k.replace('&','&amp;').replace('<','&lt;')
    out += [f'<text x="20" y="{y+15}" font-family="sans-serif" font-size="13">{label}</text>',f'<rect x="280" y="{y}" width="{v*55}" height="20" fill="#2563eb"/>',f'<text x="{290+v*55}" y="{y+15}" font-family="sans-serif" font-size="13">{v}</text>']
out.append('</svg>')
(root/'figures'/'source_inventory.svg').write_text('\n'.join(out))
