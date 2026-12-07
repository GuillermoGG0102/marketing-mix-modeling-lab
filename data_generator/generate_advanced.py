"""Independent advanced panel with explicit confounding and six causal media channels."""
import csv,math,random
from pathlib import Path
from datetime import date,timedelta
rng=random.Random(82)
root=Path("datasets/advanced");root.mkdir(parents=True,exist_ok=True)
params={"search":(.25,18000,45000),"social":(.5,15000,38000),"tv":(.7,22000,55000),"tiktok":(.4,8000,21000),"crm":(.2,3000,12000),"ooh":(.65,10000,24000)}
panel=[];truth=[];media=[]
for region,scale in [("Madrid",1),("Catalunya",.85),("Andalucia",.7),("Valencia",.55)]:
    stock=dict.fromkeys(params,0.)
    demand=0
    for t in range(208):
        week=(date(2023,1,2)+timedelta(weeks=t)).isoformat()
        season=math.sin(2*math.pi*t/52)
        demand=.65*demand+rng.gauss(0,1)
        confidence=100+3*demand
        competitor=max(0,rng.gauss(15000+2000*season,3000))
        promo=int(week[5:7]=="11" or rng.random()<.08)
        price=100-15*promo+rng.gauss(0,2)
        baseline=scale*(95000+100*t+12000*season+15000*promo-600*(price-100)+4000*demand-.3*competitor)
        key=dict(week=week,region=region)
        row=dict(**key,trend=t,season=season,confidence=confidence,competitor_spend=competitor,promo=promo,price=price)
        effects={}
        for ch,(a,h,b) in params.items():
            spend=max(0,scale*h*(1+.2*season+.35*promo+.12*demand+rng.gauss(0,.3)))
            stock[ch]=spend+a*stock[ch]
            effects[ch]=scale*b*stock[ch]/(scale*h+stock[ch])
            row[ch+"_spend"]=spend
            media.append(dict(**key,channel=ch,spend=spend))
        noise=rng.gauss(0,3500*scale)
        row["revenue"]=baseline+sum(effects.values())+noise
        panel.append(row);truth.append(dict(**key,baseline=baseline,**effects,noise=noise))
def save(name,rows):
    with (root/name).open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
save("panel.csv",panel);save("media.csv",media);save("truth.csv",truth)
save("parameters.csv",[dict(channel=c,decay=a,half=h,maximum=b) for c,(a,h,b) in params.items()])
