"""T13: check candidate regulator VIN envelopes against a user-entered cell max."""
CANDIDATES={"TPS7A02":(1.5,6.0),"TLV755P":(1.45,5.5),"TPS62840":(1.8,6.5)}
def within(vin, limits): return limits[0] <= vin <= limits[1]
if __name__ == "__main__":
    for v in (4.2, 4.35):
        print(f"assumed input {v:.2f} V (scenario only)")
        for name, lim in CANDIDATES.items(): print(name, "inside datasheet VIN range" if within(v,lim) else "outside datasheet VIN range", lim)
