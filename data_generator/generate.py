"""Generate reproducible weekly regional marketing data and hidden truth."""
import csv, math, random
from pathlib import Path
from datetime import date, timedelta
rng = random.Random(42)
channels = {"search":(.25,18000,45000),"social":(.5,15000,38000),"tv":(.7,22000,55000)}
root=Path("datasets")
(root/"ground_truth").mkdir(parents=True,exist_ok=True)
rows=[]; truth=[]
for region,scale in [("Madrid",1),("Catalunya",.85),("Andalucia",.7),("Valencia",.55)]:
    stock=dict.fromkeys(channels,0.)
    for t in range(208):
        week=date(2023,1,2)+timedelta(weeks=t)
        season=math.sin(2*math.pi*t/52)
        promo=int(week.month==11 or rng.random()<.08)
        price=100-15*promo+rng.gauss(0,2)
        baseline=scale*(90000+100*t+12000*season+18000*promo-600*(price-100))
        row={"week":week.isoformat(),"region":region,"price":round(price,2),"promo":promo,"season":round(season,6),"trend":t}
        effects={}
        for ch,(decay,half,maximum) in channels.items():
            spend=round(scale*max(0,rng.gauss(half*(1+.25*season+.5*promo),half*.35)),2)
            stock[ch]=spend+decay*stock[ch]
            effects[ch]=scale*maximum*stock[ch]/(scale*half+stock[ch])
            row[ch+"_spend"]=spend
        noise=rng.gauss(0,3500*scale)
        row["revenue"]=round(baseline+sum(effects.values())+noise,2)
        rows.append(row)
        truth.append({"week":row["week"],"region":region,"baseline":baseline,**effects,"noise":noise})
def save(path, records):
    with open(path,"w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(records[0])); w.writeheader(); w.writerows(records)
save(root/"mmm_weekly.csv",rows)
save(root/"ground_truth"/"contributions.csv",truth)
print(f"Generated {len(rows)} rows")
