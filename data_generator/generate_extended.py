"""Additional synthetic operational metrics; no claim of independent causal effects."""
import csv,random,math
from pathlib import Path
rng=random.Random(314)
root=Path("datasets"); out=root/"raw";out.mkdir(exist_ok=True)
with (root/"mmm_weekly.csv").open() as f: rows=list(csv.DictReader(f))
def save(name,rs):
    with (out/name).open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rs[0]));w.writeheader();w.writerows(rs)
media=[];sales=[];web=[];economy=[]
for r in rows:
    key={k:r[k] for k in ["week","region"]}
    rev=float(r["revenue"]);price=float(r["price"])
    for ch,cpm,ctr in [("search",25,.045),("social",8,.012),("tv",12,None)]:
        spend=float(r[ch+"_spend"])
        impressions=round(spend*1000/(cpm*rng.uniform(.85,1.15)))
        media.append(dict(**key,channel=ch,spend=spend,impressions=impressions,clicks=round(impressions*ctr*rng.uniform(.8,1.2)) if ctr else ""))
    orders=max(1,round(rev/(price*rng.uniform(1.1,1.4))))
    sales.append(dict(**key,revenue=rev,orders=orders,units=round(orders*1.3),gross_margin=round(rev*rng.uniform(.35,.45),2)))
    web.append(dict(**key,sessions=round(orders/rng.uniform(.015,.035)),orders=orders))
    economy.append(dict(**key,consumer_confidence=round(100+4*math.sin(int(r["trend"])/30)+rng.gauss(0,1),2)))
save("media_metrics.csv",media);save("sales_operations.csv",sales);save("web_analytics.csv",web);save("economic_factors.csv",economy)
print("Extended operational sources generated")
