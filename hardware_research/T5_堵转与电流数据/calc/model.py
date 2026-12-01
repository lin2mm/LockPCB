"""Illustrative lock motor/cell sag model. All R and motor-current values are hypotheses."""
import csv, math
from pathlib import Path
OUT=Path(__file__).parent
Voc_values=[3.0,3.7,4.2]
Rcell_values=[.03,.08,.15]
Rpath_values=[.02,.05,.10]
I_values=[.3,1.,2.,3.]
with (OUT/'sag_sweep.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator=chr(10)); w.writerow(['Voc_V','Rcell_ohm_assumed','Rpath_ohm_assumed','I_A_assumed','Vload_V_model','Ploss_W_model'])
 for v in Voc_values:
  for rc in Rcell_values:
   for rp in Rpath_values:
    for i in I_values: w.writerow([v,rc,rp,i,round(v-i*(rc+rp),4),round(i*i*(rc+rp),4)])
# Capacitor-only bound for constant current: dV=I*t/C. No ESR/source contribution modeled.
with (OUT/'capacitor_sweep.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator=chr(10)); w.writerow(['I_A_assumed','duration_ms_assumed','C_uF_assumed','deltaV_V_ideal'])
 for i in [.3,1.,2.]:
  for ms in [10,50,100]:
   for c in [470,1000,2200]: w.writerow([i,ms,c,round(i*(ms/1000)/(c*1e-6),4)])
# SVG plot of loaded voltage vs current for nominal illustrative resistance
W,H=850,440; left,top=80,50; pw,ph=690,300
lines=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">','<rect width="100%" height="100%" fill="white"/>','<text x="80" y="28" font-family="sans-serif" font-size="18">Illustrative Vload = Voc - I(Rcell+Rpath), assumptions only</text>']
for j in range(5):
 y=top+ph*j/4; val=4.4-j*.4; lines.append(f'<path d="M{left} {y}H{left+pw}" stroke="#ddd"/><text x="35" y="{y+5}" font-family="sans-serif" font-size="12">{val:.1f} V</text>')
for j in range(7):
 x=left+pw*j/6; lines.append(f'<path d="M{x} {top}V{top+ph}" stroke="#eee"/><text x="{x-5}" y="{top+ph+20}" font-family="sans-serif" font-size="12">{j/2:.1f}</text>')
for voc,color,label,r in [(3.0,'#dc2626','Voc 3.0V',.13),(3.7,'#2563eb','Voc 3.7V',.13),(4.2,'#16a34a','Voc 4.2V',.13)]:
 pts=[]
 for j in range(61):
  i=j/10; v=voc-i*r; x=left+pw*i/3; y=top+ph*(4.4-v)/1.6; pts.append(f'{x:.1f},{y:.1f}')
 lines.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="3"/>')
 lines.append(f'<text x="{left+pw-110}" y="{top+25+{3.0:0,3.7:25,4.2:50}[voc]}" font-family="sans-serif" font-size="12" fill="{color}">{label}</text>')
lines += ['<text x="350" y="405" font-family="sans-serif" font-size="14">Motor current (A)</text>','<text x="80" y="430" font-family="sans-serif" font-size="12" fill="#555">Rcell=0.08Ω + Rpath=0.05Ω assumed. Not measured; do not select limits from this plot.</text>','</svg>']
(OUT/'figures'/'sag_curve.svg').write_text('\n'.join(lines))
print('wrote',OUT/'sag_sweep.csv',OUT/'capacitor_sweep.csv',OUT/'figures'/'sag_curve.svg')
