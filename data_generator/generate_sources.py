"""Split the reproducible panel into realistic source tables."""
import csv
from pathlib import Path
from collections import defaultdict
root=Path("datasets")
with (root/"mmm_weekly.csv").open() as f:
    rows=list(csv.DictReader(f))
raw=root/"raw"; raw.mkdir(exist_ok=True)
def write(name, columns, records):
    with (raw/name).open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=columns); w.writeheader(); w.writerows(records)
keys=["week","region"]
for name,cols in [("sales.csv",["revenue"]),("pricing.csv",["price","promo"]),("calendar.csv",["season","trend"]),("google_ads.csv",["search_spend"]),("meta_ads.csv",["social_spend"]),("offline_media.csv",["tv_spend"])]:
    columns=keys+cols
    write(name,columns,[{k:r[k] for k in columns} for r in rows])
# Deliberate quality defects, separate from clean sources.
dirty=[dict(r) for r in rows]
dirty[10]["search_spend"]=""
dirty[20]["social_spend"]="-100"
dirty.append(dict(dirty[30]))
write("quality_challenge.csv",list(rows[0]),dirty)
print("Created six source tables and one dirty challenge.")
