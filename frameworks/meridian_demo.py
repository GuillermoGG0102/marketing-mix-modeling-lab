"""Meridian starter adapter. Check installed version against official docs."""
import pandas as pd
from meridian.data import load
from meridian.model import model, spec
d=pd.read_csv("datasets/mmm_weekly.csv")
m=pd.read_csv("datasets/raw/media_metrics.csv")
p=m.pivot(index=["week","region"],columns="channel",values="impressions").add_suffix("_impressions").reset_index()
d=d.merge(p,on=["week","region"],validate="one_to_one")
d["population"]=d.region.map({"Madrid":6800000,"Catalunya":7900000,"Andalucia":8500000,"Valencia":5100000})
channels=["search","social","tv"]
media=[c+"_impressions" for c in channels]; spend=[c+"_spend" for c in channels]
coords=load.CoordToColumns(time="week",geo="region",kpi="revenue",population="population",controls=["price","promo","season","trend"],media=media,media_spend=spend)
loader=load.DataFrameDataLoader(df=d,coord_to_columns=coords,kpi_type="revenue",media_to_channel=dict(zip(media,channels)),media_spend_to_channel=dict(zip(spend,channels)))
mmm=model.Meridian(input_data=loader.load(),model_spec=spec.ModelSpec())
mmm.sample_prior(100)
mmm.sample_posterior(n_chains=4,n_adapt=500,n_burnin=500,n_keep=500)
