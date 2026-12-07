from pathlib import Path
import pandas as pd
root=Path("datasets/raw")
keys=["week","region"]
names=["sales","pricing","calendar","google_ads","meta_ads","offline_media"]
tables=[pd.read_csv(root/(n+".csv")) for n in names]
for name,t in zip(names,tables):
    assert not t.duplicated(keys).any(), name
    assert not t.isna().any().any(), name
d=tables[0]
for t in tables[1:]:
    d=d.merge(t,on=keys,how="outer",validate="one_to_one",indicator=True)
    assert d["_merge"].eq("both").all()
    d=d.drop(columns="_merge")
assert len(d)==832
assert (d.filter(like="_spend")>=0).all().all()
d.to_csv("datasets/mmm_rebuilt_python.csv",index=False)
print(d.groupby("region").revenue.agg(["count","sum"]))
