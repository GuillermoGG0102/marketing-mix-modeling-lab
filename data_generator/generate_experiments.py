"""Synthetic randomized matched-pair geo experiment."""
import csv,random
from pathlib import Path
rng=random.Random(2026)
rows=[]
for pair in range(1,31):
    treated=rng.randrange(2)
    base=rng.uniform(80000,150000)
    shock=rng.gauss(3000,1500)
    for geo in range(2):
        t=int(geo==treated)
        pre=base+rng.gauss(0,2000)
        spend=5000*t
        post=pre+shock+2.4*spend+rng.gauss(0,3500)
        rows.append(dict(pair=pair,geo=f"G{pair:02d}_{geo}",treated=t,pre=round(pre,2),post=round(post,2),incremental_spend=spend))
Path("datasets").mkdir(exist_ok=True)
with open("datasets/experiments.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
