"""T15: summarize one measured event CSV (time_s,current_a,vbat_v,vlogic_v). No synthetic data."""
import csv,sys,statistics
if len(sys.argv)!=2: raise SystemExit("usage: event_metrics.py measured_event.csv")
rows=list(csv.DictReader(open(sys.argv[1],newline="",encoding="utf-8")))
if not rows: raise SystemExit("empty measurement file")
for key in ("current_a","vbat_v","vlogic_v"):
    vals=[float(r[key]) for r in rows]
    print(key, "min",min(vals),"max",max(vals),"median",statistics.median(vals),"N",len(vals))
